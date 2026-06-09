import time
import streamlit as st

from pipeline.research_pipeline import run_research_pipeline


st.set_page_config(
    page_title="ResearchMind",
    page_icon="🔬",
    layout="wide"
)

st.title("🔬 ResearchMind")
st.caption("Multi-Agent Research System")

if "result" not in st.session_state:
    st.session_state.result = None

with st.sidebar:
    st.header("Pipeline")

    st.markdown("""
1. Planner Agent
2. Search Agent
3. Reader Agent
4. Verifier Agent
5. Writer Agent
6. Critic Agent
7. Revision Agent
""")

topic = st.text_input(
    "Research Topic",
    placeholder="e.g. Future of Agentic AI"
)

run_button = st.button(
    "Run Research Pipeline",
    use_container_width=True
)

if run_button:

    if not topic.strip():
        st.warning("Please enter a research topic.")
        st.stop()

    start_time = time.time()


    try:
        with st.spinner(
            "Running research pipeline..."):
            result = run_research_pipeline(
                topic
                )
        st.session_state.result = result

    except Exception as e:
        st.error(f"Pipeline failed: {str(e)}")

        st.stop()    

    st.session_state.result = result

    elapsed = round(time.time() - start_time, 2)

    st.success(
        f"Research completed in {elapsed} seconds."
    )

result = st.session_state.result

if result:

    st.divider()

    tab1, tab2, tab3, tab4, tab5, tab6, tab7 = st.tabs([
        "Research Plan",
        "Search Results",
        "Reader Output",
        "Verification",
        "Report",
        "Critic",
        "Revised Report"
    ])

    with tab1:

        st.subheader("Research Plan")

        if result.plan:
            for item in result.plan:
                st.markdown(f"- {item}")

    with tab2:

        st.subheader("Search Results")

        st.text_area(
            "Search Output",
            value=result.search_results,
            height=500
        )

    with tab3:

        st.subheader("Reader Output")

        st.text_area(
            "Scraped Research",
            value=result.scraped_content,
            height=500
        )

        if result.source_documents:

            st.subheader("Source Documents")

            for source in result.source_documents:


                with st.expander(
                    f"Source {source['source_id']} - {source['url']}"
                    ):

                    st.write(
                        source["content"][:4000]
                    )

    with tab4:

        st.subheader("Verification Results")

        verification_text = "\n\n".join(
            result.verified_facts
        )

        st.markdown(verification_text)

    with tab5:

        st.subheader("Generated Report")

        st.markdown(result.report)

        st.download_button(
            label="Download Report",
            data=result.report,
            file_name="research_report.md",
            mime="text/markdown"
        )

    with tab6:

        st.subheader("Critic Feedback")

        st.markdown(result.feedback)

    with tab7:

        st.subheader("Final Revised Report")

        st.markdown(result.revised_report)

        st.download_button(
            label="Download Revised Report",
            data=result.revised_report,
            file_name=(f"revised_report_"f"{int(time.time())}.md"),
            mime="text/markdown"
        )

    st.divider()

    with st.expander("Pipeline Summary"):

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Research Areas",
                len(result.plan)
            )

        with col2:
            st.metric(
                "Source Documents",
                len(result.source_documents)
            )

        with col3:
            st.metric(
                "Verified Findings",
                len(result.verified_facts)
            )