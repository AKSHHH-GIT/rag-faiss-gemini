import os
from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

VECTOR_PATH = "vectorstore"


def main():
    print("Loading vector database...")

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vectorstore = FAISS.load_local(
        VECTOR_PATH,
        embeddings,
        allow_dangerous_deserialization=True
    )

    retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        temperature=0
    )

    prompt_template = """
You are an AI assistant.
Answer the question ONLY using the provided context.
If the answer is not in the context, say "I don't know."

Context:
{context}

Question:
{question}
"""

    prompt = ChatPromptTemplate.from_template(prompt_template)

    while True:
        query = input("\nAsk a question (or type 'exit'): ")
        if query.lower() == "exit":
            break

        try:
            docs = retriever.invoke(query)

            context = "\n\n".join([doc.page_content for doc in docs])

            formatted_prompt = prompt.format(
                context=context,
                question=query
            )

            response = llm.invoke(formatted_prompt)

            print("\nAnswer:\n", response.content)

            print("\nSources:")
            for doc in docs:
                print(doc.metadata)

        except Exception as e:
            print("\n❌ Error occurred:")
            print(e)


if __name__ == "__main__":
    main()