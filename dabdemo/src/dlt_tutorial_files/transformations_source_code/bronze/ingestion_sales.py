from pyspark import pipelines as dp

sales_rules={
    "rule_1":"sales_id IS NOT NULL"
}

dp.create_streaming_table(
    name='sales_stg',
    expect_all_or_drop=sales_rules
)

@dp.append_flow(target='sales_stg')
def load_sales_east():
    return spark.readStream.table('dltvara.source.sales_east')

@dp.append_flow(target='sales_stg')
def load_sales_west():
    return spark.readStream.table('dltvara.source.sales_west')