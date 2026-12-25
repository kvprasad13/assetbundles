from  pyspark import pipelines as dp
from  pyspark.sql.functions import sum
@dp.materialized_view(
    name='business_sales'
)
def business_sales():

    df_cust = spark.table('dim_customers')
    df_prod = spark.table('dim_products')
    df_sales = spark.table('fact_sales')
  
    df_join = df_sales.join(df_cust, df_sales.customer_id == df_cust.customer_id, 'inner') \
                  .join(df_prod, df_sales.product_id == df_prod.product_id, 'inner')
    
    df_prun = df_join.select('region','category','total_amount').groupBy('region','category').agg(sum('total_amount').alias('total_sales'))
    return df_prun
