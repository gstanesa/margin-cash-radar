"""Run the isolated cloud build with a timeout on every adapter connection."""
import os
from unittest.mock import patch

import snowflake.connector
from dbt.cli.main import dbtRunner

connect = snowflake.connector.connect


def bounded_connect(**kwargs):
    if kwargs["role"].upper() in {"ACCOUNTADMIN", "SYSADMIN", "SECURITYADMIN"}:
        raise ValueError("Use a dedicated development role")
    for key, expected in (("database", "MARGIN_CASH_RADAR"), ("schema", "DBT_RADAR"),
                          ("warehouse", "COMPUTE_WH")):
        if kwargs[key].upper() != expected:
            raise ValueError(f"Unexpected {key}")
    kwargs["session_parameters"].update(STATEMENT_TIMEOUT_IN_SECONDS=30,
                                        QUERY_TAG="radar_dev_build")
    conn = connect(**kwargs)
    with conn.cursor() as cursor:
        cursor.execute("show parameters like 'STATEMENT_TIMEOUT_IN_SECONDS' in session")
        if int(cursor.fetchone()[1]) != 30:
            conn.close()
            raise RuntimeError("Session timeout check failed")
    return conn


if __name__ == "__main__":
    with patch.object(snowflake.connector, "connect", bounded_connect):
        result = dbtRunner().invoke(["build", "--target", "cloud", "--threads", "1",
                                     "--profiles-dir", os.environ["DBT_PROFILES_DIR"]])
    raise SystemExit(0 if result.success else 1)
