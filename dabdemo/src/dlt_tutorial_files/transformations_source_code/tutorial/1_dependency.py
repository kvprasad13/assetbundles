# from pyspark import pipelines as dp
# from pyspark.sql.functions import lower,col

# @dp.table(name='staging_orders')
# def staging_orders():
#     df = spark.readStream.table('dltvara.source.orders')
#     return df

# @dp.temporary_view(name='transformed_orders')
# def transformed_orders():
#     df = spark.readStream.table('staging_orders')
#     df = df.withColumn('order_status',lower(col('order_status')))
#     return df

# @dp.table(name='aggregated_orders')
# def aggregated_orders():
#     df = spark.readStream.table('transformed_orders')
#     df = df.groupBy('order_status').count()
#     return df