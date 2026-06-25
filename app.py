import streamlit as st

st.set_page_config(
    page_title="Singapore Government Schemes RAG Assistant",
    page_icon="🇸🇬",
)

st.title("🇸🇬 Singapore Government Schemes RAG Assistant")

st.write(
    "Ask a question about Singapore government schemes such as Baby Bonus, "
    "ComCare, GST Voucher, Assurance Package, or Large Families Scheme."
)

st.info("App loaded successfully. Enter a question below.")

question = st.text_input("Enter your question:")

top_k = st.slider(
    "Number of retrieved chunks",
    min_value=1,
    max_value=5,
    value=3,
)

if st.button("Ask"):
    if not question.strip():
        st.warning("Please enter a question first.")
    else:
        with st.spinner("Loading RAG system and generating answer..."):
            from src.rag_answer import answer_question

            answer, chunks = answer_question(question, top_k=top_k)

        st.subheader("Answer")
        st.write(answer)

        st.subheader("Retrieved Sources")

        for i, chunk in enumerate(chunks, start=1):
            metadata = chunk["metadata"]

            with st.expander(f"Source {i}: {metadata['scheme']}"):
                st.write(f"URL: {metadata['source_url']}")
                st.write(f"Chunk ID: {metadata['chunk_id']}")
                st.write(f"Distance: {chunk['distance']}")
                st.write(chunk["text"])