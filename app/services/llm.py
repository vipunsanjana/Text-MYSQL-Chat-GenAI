from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from app.utils.config import GEMINI_API_KEY

# Import the new Google GenAI types
from google import genai
from google.genai import types

def get_llm(load_from_hugging_face=False):
    if load_from_hugging_face:
        llm = HuggingFaceEndpoint(
            repo_id="Qwen/Qwen2.5-VL-7B-Instruct",
            model="Qwen2.5-VL-7B-Instruct",
            task="text-generation",
            provider="hyperbolic",
                  model_kwargs={
                "temperature": 0.2,
                "max_new_tokens": 2048
            }

        )
        return ChatHuggingFace(llm=llm)

    client = genai.Client(api_key=GEMINI_API_KEY)
    
    tools = types.Tool(function_declarations=[])  
    config = types.GenerateContentConfig(tools=[tools])

    # Pass the client and config into the LLM wrapper
    return ChatGoogleGenerativeAI(
        model="gemini-3-flash-preview",  # New preview model
        temperature=0.0,
        max_output_tokens=2048,
        google_api_key=GEMINI_API_KEY,
        client=client,
        config=config
    )


def write_sql_query(llm, schema_func, question: str):
    template = """Based on the table schema below, write a SQL query to answer the user's question.
        Schema: {schema}
        Question: {question}
        SQL Query:"""

    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", "Convert the user's question into a SQL query only. Do NOT include quotes, prefixes, or extra text."),
            ("human", template),
        ]
    )

    chain = (
        RunnablePassthrough.assign(
            schema=lambda _: schema_func(),
            question=lambda _: question
        )
        | prompt
        | llm
        | StrOutputParser()
    )

    result = chain.invoke({})
    return result.replace("```sql", "").replace("```", "").strip()


def answer_user_query(llm, schema_func, question: str, sql_query: str, sql_result: str):
    template = """Based on the schema, question, SQL query, and SQL response, write a natural language answer.
Schema: {schema}
Question: {question}
SQL Query: {query}
SQL Response: {response}"""

    prompt_response = ChatPromptTemplate.from_messages(
        [
            ("system", "Convert the SQL response into a clear natural language answer."),
            ("human", template),
        ]
    )

    chain_response = (
        RunnablePassthrough.assign(
            schema=lambda _: schema_func(),
            question=lambda _: question,
            query=lambda _: sql_query,
            response=lambda _: str(sql_result)
        )
        | prompt_response
        | llm
        | StrOutputParser()
    )

    return chain_response.invoke({})
