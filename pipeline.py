from agents import (
    build_reader_agent,
    build_search_agent,
    writer_chain,
    critic_chain,
)


def run_research_pipeline(topic: str) -> dict:
    if not topic or not topic.strip():
        raise ValueError("Research topic cannot be empty.")

    topic = topic.strip()
    state = {}

    print("\n" + "=" * 50)
    print("STEP 1 - SEARCH AGENT")
    print("=" * 50)

    search_agent = build_search_agent()

    search_result = search_agent.invoke({
        "messages": [
            (
                "user",
                f"Find recent, reliable and detailed information about: {topic}",
            )
        ]
    })

    state["search_results"] = search_result["messages"][-1].content
    print(state["search_results"])

    print("\n" + "=" * 50)
    print("STEP 2 - READER AGENT")
    print("=" * 50)

    reader_agent = build_reader_agent()

    reader_result = reader_agent.invoke({
        "messages": [
            (
                "user",
                f"""Based on these search results about '{topic}',
pick the most relevant URL and scrape it for deeper content.

Search Results:
{state['search_results'][:1500]}""",
            )
        ]
    })

    state["scraped_content"] = reader_result["messages"][-1].content
    print(state["scraped_content"])

    print("\n" + "=" * 50)
    print("STEP 3 - WRITER")
    print("=" * 50)

    research_combined = (
        f"SEARCH RESULTS:\n{state['search_results']}\n\n"
        f"DETAILED SCRAPED CONTENT:\n{state['scraped_content']}"
    )

    state["report"] = writer_chain.invoke({
        "topic": topic,
        "research": research_combined,
    })

    print(state["report"])

    print("\n" + "=" * 50)
    print("STEP 4 - CRITIC")
    print("=" * 50)

    state["feedback"] = critic_chain.invoke({
        "report": state["report"],
    })

    print(state["feedback"])

    return state


if __name__ == "__main__":
    research_topic = input("\nEnter a research topic: ")
    run_research_pipeline(research_topic)