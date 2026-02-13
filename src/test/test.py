# Databricks notebook source
# MAGIC %md
# MAGIC # Simple Connection Test
# MAGIC 
# MAGIC This is a simple test to verify Databricks connection.

# COMMAND ----------

print("Hello, World!")
print("✅ If you see this message, your Databricks connection is working!")

# COMMAND ----------

# Test Spark availability
try:
    print(f"✅ Spark version: {spark.version}")
except Exception as e:
    print(f"❌ Error: {e}")
