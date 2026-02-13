# Databricks notebook source
# MAGIC %md
# MAGIC # Databricks Connection Test
# MAGIC 
# MAGIC This notebook tests your connection to Azure Databricks and verifies that code can run on your cluster.

# COMMAND ----------

# Test 1: Verify Python is working
print("✅ Python is working!")
print(f"Python version: {__import__('sys').version}")

# COMMAND ----------

# Test 2: Verify Spark is available
try:
    print("✅ Spark is available!")
    print(f"Spark version: {spark.version}")
    print(f"Spark app name: {spark.sparkContext.appName}")
except Exception as e:
    print(f"❌ Spark error: {e}")

# COMMAND ----------

# Test 3: Verify dbutils is available
try:
    print("✅ dbutils is available!")
    # Test dbutils.fs
    print(f"Current working directory: {dbutils.fs.pwd()}")
except Exception as e:
    print(f"❌ dbutils error: {e}")

# COMMAND ----------

# Test 4: Get cluster information
try:
    cluster_info = spark.conf.get("spark.databricks.clusterUsageTags.clusterName", "Unknown")
    print(f"✅ Cluster name: {cluster_info}")
    
    cluster_id = spark.conf.get("spark.databricks.clusterUsageTags.clusterId", "Unknown")
    print(f"✅ Cluster ID: {cluster_id}")
    
    runtime_version = spark.conf.get("spark.databricks.clusterUsageTags.runtimeVersion", "Unknown")
    print(f"✅ Runtime version: {runtime_version}")
except Exception as e:
    print(f"❌ Cluster info error: {e}")

# COMMAND ----------

# Test 5: Test basic Spark operation
try:
    # Create a simple DataFrame
    data = [(1, "Alice"), (2, "Bob"), (3, "Charlie")]
    df = spark.createDataFrame(data, ["id", "name"])
    
    print("✅ Spark DataFrame created successfully!")
    print("\nSample data:")
    df.show()
    
    print(f"\n✅ Total rows: {df.count()}")
except Exception as e:
    print(f"❌ Spark operation error: {e}")

# COMMAND ----------

# Test 6: Test file system access
try:
    # List root directory
    files = dbutils.fs.ls("/")
    print("✅ File system access working!")
    print(f"\nRoot directory contents ({len(files)} items):")
    for file_info in files[:5]:  # Show first 5 items
        print(f"  - {file_info.name} ({file_info.size} bytes)")
except Exception as e:
    print(f"❌ File system error: {e}")

# COMMAND ----------

# Test 7: Test SQL execution
try:
    # Create a temporary view
    df.createOrReplaceTempView("test_table")
    
    # Run SQL query
    result = spark.sql("SELECT COUNT(*) as total FROM test_table")
    count = result.collect()[0]["total"]
    
    print("✅ SQL execution working!")
    print(f"✅ Query result: {count} rows")
    
    # Clean up
    spark.sql("DROP VIEW IF EXISTS test_table")
except Exception as e:
    print(f"❌ SQL execution error: {e}")

# COMMAND ----------

# MAGIC %md
# MAGIC ## 🎉 Connection Test Complete!
# MAGIC 
# MAGIC If you see all ✅ checkmarks above, your Databricks connection is working correctly!
# MAGIC 
# MAGIC **Next steps:**
# MAGIC - You can now run your Databricks notebooks from Cursor
# MAGIC - Use `Cmd+Enter` (Mac) or `Ctrl+Enter` (Windows/Linux) to run individual cells
# MAGIC - Use `Cmd+Shift+Enter` to run all cells
