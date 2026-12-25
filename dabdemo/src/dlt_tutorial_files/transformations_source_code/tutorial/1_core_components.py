# from pyspark import pipelines as dp

# @dp.table(name='first_steaming_table')
# def first_streaming_table():
#     return spark.readStream.table('dltvara.source.orders')
  

# @dp.materialized_view(name='first_mat_view')
# def first_mat_view():
#     return spark.read.table('dltvara.source.orders')

# @dp.temporary_view(name='first_batch_view')
# def first_batch_view():
#     return spark.read.table('dltvara.source.orders')

# @dp.temporary_view(name='first_streaming_view')
# def first_streaming_view():
#     return spark.readStream.table('dltvara.source.orders')