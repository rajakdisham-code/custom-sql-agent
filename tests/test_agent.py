# from app.agent import sql_agent


# questions = [
#     "How many customers are from Mumbai?",
#     "Show me all products.",
#     "Which customer placed the most orders?",
#     "What is the total value of all orders?",
#     "Show each customer and the products they ordered.",
# ]


# for question in questions:
#     print("\n" + "=" * 60)
#     print("QUESTION:", question)
#     print("=" * 60)

#     try:
#         result = sql_agent(question)
#         print("ANSWER:", result)
#     except Exception as e:
#         print("ERROR:", e)

from app.agent import sql_agent

question = "Show each customer and the products they ordered."

print(sql_agent(question))

from app.agent import sql_agent

questions = [
    "How many customers are from Mumbai?",
    "Which customer placed the most orders?",
    "What is the total value of all orders?",
    "Show each customer and the products they ordered.",
]

for question in questions:
    print("\n" + "=" * 60)
    print(question)
    print("=" * 60)

    try:
        print(sql_agent(question))
    except Exception as e:
        print("ERROR:", e)