from pandas import read_sql, to_datetime, pivot_table
from sqlalchemy import create_engine
from decouple import config


# Наши креды из .env
POSTGRES_USER = config("POSTGRES_USER")
POSTGRES_PASSWORD = config("POSTGRES_PASSWORD")
HOST = config("HOST")
PORT = config("PORT")
POSTGRES_DB = config("POSTGRES_DB")


# Тут подключаемся к бд
engine = create_engine(
    f"postgresql+psycopg2://{POSTGRES_USER}:{POSTGRES_PASSWORD}@{HOST}:{PORT}/{POSTGRES_DB}"
)
conn = engine.connect()
print("Подключение успешно!")
conn.close()


# Сами SQL-запросы
queries = {
    "customers_ny": "SELECT * FROM customers WHERE city = 'New York';",
    "orders_count": "SELECT customer_id, COUNT(*) AS total_orders FROM orders GROUP BY customer_id;",
    "max_customer": """
        SELECT c.customer_id, c.name, SUM(o.amount) AS total_amount
        FROM customers c
        JOIN orders o ON c.customer_id = o.customer_id
        GROUP BY c.customer_id, c.name
        ORDER BY total_amount DESC
        LIMIT 1;
    """,
    "orders": "SELECT * FROM orders;",
    "orders_by_city": """
        SELECT c.city, SUM(o.amount) AS total_amount
        FROM customers c
        JOIN orders o ON c.customer_id = o.customer_id
        GROUP BY c.city;
    """,
    "orders_by_month": """
        SELECT DATE_TRUNC('month', order_date) AS order_month, SUM(amount) AS total_amount
        FROM orders
        GROUP BY order_month
        ORDER BY order_month;
    """,
    "customers": "SELECT * FROM customers;"
}


# Выполнение запросов и сохранение CSV
dfs = {}
for name, query in queries.items():
    df = read_sql(query, engine)
    df.to_csv(f'csv/{name}.csv', index=False)
    dfs[name] = df
    print(f"Сохранено в {name}.csv")
    print('Ответ от SQL запроса:\n', df)
    print('Содержимое DataFrame:\n', df.head())


# Добавляем order_month прямо в orders.csv 
df_orders = dfs["orders"]
df_orders['order_date'] = to_datetime(df_orders['order_date'])
df_orders['order_month'] = df_orders['order_date'].dt.to_period('M')
df_orders.to_csv('csv/orders.csv', index=False)
print("Обновлено orders.csv с колонкой order_month")


# Сводная таблица: сумма заказов по каждому городу и месяцу 
df_customers = dfs["customers"]
df_orders_city = df_orders.merge(df_customers[['customer_id', 'city']], on='customer_id')
df_pivot = pivot_table(
    df_orders_city,
    values='amount',
    index='city',
    columns='order_month',
    aggfunc='sum',
    fill_value=0
)
df_pivot.to_csv('csv/pivot_table.csv')
print("Сохранено в pivot_table.csv")

engine.dispose()
