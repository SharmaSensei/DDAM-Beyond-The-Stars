"""Shared setup for all Group 13 notebooks: Spark session + loading the Yelp Philadelphia tables."""
import os
import sys
import glob
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent
DATA_ROOT = PROJECT_DIR / "yelp_philadelphia" / "data"
WORK_DIR = PROJECT_DIR / "work"          # our outputs (cleaned tables, features) go here

# row counts from the instructor README, used to check the data was read completely
EXPECTED = {
    "small": {"businesses": 1267,  "reviews": 96847,  "users": 56346,  "friendships": 179127},
    "full":  {"businesses": 14575, "reviews": 967871, "users": 279928, "friendships": 845216},
}
TABLES = ["businesses", "reviews", "users", "friendships"]


def get_spark(app_name="DDAM_Group13", memory="6g"):
    # Spark workers must use the same Python as the notebook; "localhost" avoids hostname problems on some laptops
    os.environ.setdefault("PYSPARK_PYTHON", sys.executable)
    os.environ.setdefault("SPARK_LOCAL_HOSTNAME", "localhost")

    # Windows fixes: ignore an old SPARK_HOME, use Java 21 and winutils
    if os.name == "nt":
        os.environ.pop("SPARK_HOME", None)
        jdks = glob.glob(r"C:\Program Files\Eclipse Adoptium\jdk-21*")
        if jdks:
            os.environ["JAVA_HOME"] = jdks[0]
            os.environ["PATH"] = jdks[0] + r"\bin;" + os.environ["PATH"]
        if os.path.isdir(r"C:\hadoop\bin"):
            os.environ["HADOOP_HOME"] = r"C:\hadoop"
            os.environ["PATH"] = r"C:\hadoop\bin;" + os.environ["PATH"]

    from pyspark.sql import SparkSession
    spark = (
        SparkSession.builder
        .appName(app_name)
        .master("local[*]")
        .config("spark.driver.memory", memory)
        .config("spark.sql.shuffle.partitions", "16")   # 200 (default) is too many on one laptop
        .config("spark.sql.session.timeZone", "UTC")    # same results on every machine
        .config("spark.sql.ansi.enabled", "false")
        .getOrCreate()
    )
    print("Spark", spark.version, "| cores:", spark.sparkContext.defaultParallelism)
    return spark


def load_tables(spark, tier="full", check_counts=True):
    data = DATA_ROOT / tier
    tables = {name: spark.read.parquet(str(data / name)) for name in TABLES}
    if check_counts and tier in EXPECTED:
        for name, df in tables.items():
            n = df.count()
            assert n == EXPECTED[tier][name], f"{name}: {n} rows, expected {EXPECTED[tier][name]}"
        print(f"tier '{tier}': all 4 tables loaded, row counts match the README")
    return tables
