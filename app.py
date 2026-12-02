import streamlit as st
import pandas as pd
import re
from urllib.parse import urlparse

from tavily import TavilyClient
from google import genai

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Archive of Elsewhere",
    page_icon="📖",
    layout="centered"
)


# ==========================================
# 2. CUSTOM WEBSITE DESIGN
# ==========================================


st.markdown("""
<style>

/* General page */
.stApp {
    background-color: #ffffff;
}

.block-container {
    max-width: 900px;
    padding-top: 0rem;
    padding-bottom: 3rem;
}

/* Hide Streamlit's default header */
header[data-testid="stHeader"] {
    background: transparent;
}

/* Red website banner */
.site-banner {
    background-color: #990000;
    padding: 30px 40px;
    margin: 0 -1rem 35px -1rem;
    color: white;
}

.site-banner h1 {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
    font-size: 42px !important;
    font-weight: 700;
    margin: 0;
    padding: 0;
}

.site-banner p {
    color: #f3dddd !important;
    -webkit-text-fill-color: #f3dddd !important;
    font-size: 16px !important;
    margin-top: 6px;
    margin-bottom: 0;
}

/* Main section headings */
h2, h3 {
    color: #990000 !important;
}

/* Paragraphs */
p {
    color: #444444;
    font-size: 17px;
    line-height: 1.7;
}

/* Input labels */
.stTextInput label,
.stTextArea label {
    color: #990000;
    font-size: 16px !important;
    font-weight: 600;
}

/* Input fields */
.stTextInput input,
.stTextArea textarea {
    background-color: #ffffff;
    border: 1px solid #d6cccc;
    border-radius: 5px;
    color: #333333;
    font-size: 16px !important;
    
}

/* Placeholder text */
.stTextInput input::placeholder,
.stTextArea textarea::placeholder {
    color: #b8b8b8 !important;
    opacity: 1 !important;
    -webkit-text-fill-color: #b8b8b8 !important;
}

/* Input focus */
.stTextInput input:focus,
.stTextArea textarea:focus {
    border-color: #990000;
    box-shadow: 0 0 0 1px #990000;
}

/* Search button */
.stButton button,
.stButton button p,
.stButton button span,
.stButton button div {
    background-color: #990000 !important;
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
    border-color: #990000 !important;
    font-size: 14px !important;
    font-weight: 700 !important;
}

.stButton button {
    padding: 0.35rem 1rem !important;
    width: auto !important;
    min-height: 0 !important;
}

.stButton button:hover,
.stButton button:hover p,
.stButton button:hover span,
.stButton button:hover div {
    background-color: #770000 !important;
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
    border-color: #770000 !important;
}

/* Result cards */
div[data-testid="stVerticalBlockBorderWrapper"] {
    border: 1px solid #e5dada;
    border-radius: 8px;
    background-color: #ffffff;
}

/* Links */
a {
    color: #990000 !important;
}

/* AO3 link buttons */
.stLinkButton a {
    background-color: #990000 !important;
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
    border: 1px solid #990000 !important;
    border-radius: 5px !important;
    font-size: 15px !important;
    font-weight: 700 !important;
}

.stLinkButton a:hover {
    background-color: #770000 !important;
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
    border-color: #770000 !important;
}

/* Dividers */
hr {
    border-color: #e5dada;
}

/* Markdown text */
div[data-testid="stMarkdownContainer"],
div[data-testid="stMarkdownContainer"] p,
div[data-testid="stMarkdownContainer"] li,
div[data-testid="stMarkdownContainer"] strong,
div[data-testid="stMarkdownContainer"] em,
div[data-testid="stMarkdownContainer"] span {
    color: #333333 !important;
}

/* Markdown headings */
div[data-testid="stMarkdownContainer"] h1,
div[data-testid="stMarkdownContainer"] h2,
div[data-testid="stMarkdownContainer"] h3,
div[data-testid="stMarkdownContainer"] h4 {
    color: #990000 !important;
}

/* Captions */
div[data-testid="stCaptionContainer"] {
    color: #777777 !important;
}

/* Code blocks */
div[data-testid="stMarkdownContainer"] code {
    color: #333333 !important;
}

/* Footer */
.site-footer {
    text-align: center;
    color: #999999;
    font-size: 12px;
    margin-top: 35px;
    padding: 15px;
}

/* ==========================================
   LARGER TEXT AND BETTER READABILITY
========================================== */

/* General paragraphs and text */
p {
    font-size: 18px !important;
    line-height: 1.8 !important;
}

/* Main headings */
h2 {
    font-size: 30px !important;
}

h3 {
    font-size: 25px !important;
}

/* Markdown text and result summaries */
div[data-testid="stMarkdownContainer"] p,
div[data-testid="stMarkdownContainer"] li {
    font-size: 18px !important;
    line-height: 1.8 !important;
}

/* Input labels */
.stTextInput label,
.stTextArea label {
    font-size: 18px !important;
}

/* Text inside input fields */
.stTextInput input,
.stTextArea textarea {
    font-size: 18px !important;
}

/* Placeholder examples */
.stTextInput input::placeholder,
.stTextArea textarea::placeholder {
    font-size: 17px !important;
}

/* Search button */
.stButton button {
    font-size: 16px !important;
}

/* AO3 link button */
.stLinkButton a {
    font-size: 16px !important;
}

/* Small captions */
div[data-testid="stCaptionContainer"] {
    font-size: 14px !important;
}


/* Download button */
div[data-testid="stDownloadButton"] button,
div[data-testid="stDownloadButton"] button *,
div[data-testid="stDownloadButton"] button p,
div[data-testid="stDownloadButton"] button span,
div[data-testid="stDownloadButton"] button div {
    background-color: #a61e2d !important;
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
    border: 1px solid #a61e2d !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
}

div[data-testid="stDownloadButton"] button:hover,
div[data-testid="stDownloadButton"] button:hover *,
div[data-testid="stDownloadButton"] button:hover p,
div[data-testid="stDownloadButton"] button:hover span,
div[data-testid="stDownloadButton"] button:hover div {
    background-color: #861827 !important;
    border-color: #861827 !important;
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
}

/* Archive of Elsewhere custom notifications */
.aoe-success-notice,
.aoe-success-notice * {
    background-color: #fff0f0 !important;
    border-color: #990000 !important;
    color: #660000 !important;
    -webkit-text-fill-color: #660000 !important;
}

.aoe-success-notice {
    border: 1px solid #990000 !important;
    border-radius: 8px !important;
    padding: 12px 16px !important;
    margin: 12px 0 !important;
    font-size: 16px !important;
    font-weight: 700 !important;
    line-height: 1.5 !important;
}

.aoe-error-notice,
.aoe-error-notice * {
    background-color: #990000 !important;
    border-color: #770000 !important;
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
}

.aoe-error-notice {
    border: 1px solid #770000 !important;
    border-radius: 8px !important;
    padding: 12px 16px !important;
    margin: 12px 0 !important;
    font-size: 15px !important;
    line-height: 1.5 !important;
    overflow-wrap: anywhere !important;
}

.aoe-error-notice strong {
    font-weight: 700 !important;
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# 3. API CLIENTS
# ==========================================

tavily_client = TavilyClient(
    api_key=st.secrets["TAVILY_API_KEY"]
)

gemini_client = genai.Client(
    api_key=st.secrets["GEMINI_API_KEY"]
)


# ==========================================
# 4. TAVILY SEARCH FUNCTION
# ==========================================

def search_ao3(characters, keywords):

    # Split character names into individual clues
    character_list = [
        item.strip()
        for item in characters.split(",")
        if item.strip()
    ]

    # Split keywords using commas or whitespace
    keyword_list = [
        item.strip()
        for item in re.split(r"[,\s]+", keywords)
        if item.strip()
    ]

    # Store all search results
    all_results = []

    # Keep track of AO3 work IDs already found
    seen_work_ids = set()

    # Create search queries
    queries = []

    # Put all character and ship names together
    character_query = " ".join(
        f'"{character}"'
        for character in character_list
    )

    # Search using all character names together
    if character_list:

        queries.append(
            f'site:archiveofourown.org/works {character_query}'
        )

    # Search using character names and one keyword at a time
    if character_list and keyword_list:

        for keyword in keyword_list:

            queries.append(
                f'site:archiveofourown.org/works '
                f'{character_query} "{keyword}"'
            )

    # If the user only enters keywords
    elif keyword_list:

        for keyword in keyword_list:

            queries.append(
                f'site:archiveofourown.org/works "{keyword}"'
            )

    # Search using all clues together
    if character_list and keyword_list:

        keyword_query = " ".join(
            f'"{keyword}"'
            for keyword in keyword_list
        )

        queries.append(
            f'site:archiveofourown.org/works '
            f'{character_query} {keyword_query}'
        )

    # Run each search query
    for query in queries:

        response = tavily_client.search(
            query=query,
            search_depth="advanced",
            max_results=5,
            include_domains=["archiveofourown.org"]
        )

        results = response["results"]

        # Check every result
        for result in results:

            url = result.get("url", "")

            # Extract the website and page path
            parsed_url = urlparse(url)

            domain = parsed_url.netloc.lower()
            path = parsed_url.path

            # Only accept actual AO3 work URLs
            is_ao3 = domain in [
                "archiveofourown.org",
                "www.archiveofourown.org"
            ]

            is_work = re.match(
                r"^/works/(\d+)(?:/chapters/\d+)?/?$",
                path
            )

            if not is_ao3 or not is_work:
                continue

            # Extract the AO3 work ID
            work_id = is_work.group(1)

            # Skip works that have already been found
            if work_id in seen_work_ids:
                continue

            # Remember this work ID
            seen_work_ids.add(work_id)

            # Keep the result
            all_results.append(result)

    # Sort results by relevance score
    all_results.sort(
        key=lambda item: item.get("score", 0),
        reverse=True
    )

    return all_results

# ==========================================
# SFW-by-default
# ==========================================

def wants_explicit_content(user_clues):
    """Check whether the user specifically requested explicit content."""

    explicit_terms = [
        "smut",
        "explicit",
        "porn",
        "pornography",
        "sexual content",
        "blowjob",
        "blow job",
        "oral sex",
        "anal sex",
        "handjob",
        "hand job"
    ]

    clues = user_clues.lower()

    return any(term in clues for term in explicit_terms)


def contains_explicit_content(result):
    """Check whether a search result contains explicit-content indicators."""

    text_to_check = " ".join([
        str(result.get("title", "")),
        str(result.get("content", "")),
        str(result.get("url", ""))
    ]).lower()

    explicit_terms = [
        "rating: explicit",
        "rating: mature",
        "explicit sexual content",
        "graphic sexual content",
        "sexual content",
        "sexually explicit",
        "blowjob",
        "blow job",
        "blowjobs",
        "oral sex",
        "anal sex",
        "handjob",
        "hand job",
        "pornography",
        "pornographic",
        "smut",
        "erotic",
        "explicit sex"
    ]

    return any(term in text_to_check for term in explicit_terms)


def filter_explicit_results(results, user_clues):
    """Exclude explicit-content results unless specifically requested."""

    # Allow results if the user specifically asks for explicit content
    if wants_explicit_content(user_clues):
        return results

    safe_results = []

    for result in results:
        if not contains_explicit_content(result):
            safe_results.append(result)

    return safe_results

# ==========================================
# 5. GEMINI SUMMARY FUNCTION
# ==========================================

def summarize_fic(result, user_clues):

    # Get the information retrieved by Tavily
    title = result.get("title", "Unknown title")
    url = result.get("url", "No URL available")
    content = result.get("content", "")

    # Check whether Tavily retrieved enough information
    if not content.strip():

        return (
            "Not enough information was retrieved "
            "to generate a summary."
        )

    # Limit the amount of source text sent to Gemini
    content = content[:5000]

    # Create the prompt for Gemini
    prompt = f"""
    You are a fanfiction recommendation assistant for Archive of Elsewhere,
    a web app that helps users discover new fanfiction on Archive of Our Own (AO3).

    A user is looking for new fanfiction to read based on their interests:

    {user_clues}

    Tavily retrieved the following information about a potential recommendation:

    Title: {title}

    AO3 URL: {url}

    Retrieved description or content:
    {content}

    Your task is to evaluate this fanfiction as a potential recommendation
    for the user.

    Please provide:

    1. **Brief Analysis**
    Summarise what the retrieved information tells us about this
    fanfiction. Mention its premise, themes, characters, or plot
    when this information is available.

    2. **Why You Might Like It**
    Explain how the fanfiction connects to the user's requested
    characters, ships, themes, tropes, keywords, or plot preferences.
    Identify specific points of overlap rather than making vague
    claims.

    3. **What to Expect**
    Highlight any additional details that might interest the user,
    such as an interesting premise, relevant themes, or notable
    character dynamics, but only when supported by the retrieved text.

    IMPORTANT RULES:

    - Treat the user's input as reading preferences, NOT clues to
    identify a previously read fanfiction.
    - Your goal is to help users discover new stories they might enjoy.
    - Only use information explicitly present in the retrieved text.
    - Do not invent characters, relationships, ships, plot points,
    themes, or events.
    - Do not assume that a character or ship is present unless the
    retrieved information supports it.
    - Do not pretend that you have read the entire fanfiction.
    - Distinguish between confirmed matches and possible similarities.
    - If the retrieved information is limited to metadata or a short
    description, make that limitation clear.
    - If there is insufficient information to evaluate a particular
    preference, say so instead of guessing.
    - Do not claim that a fanfiction is a perfect match or guarantee
    that the user will enjoy it.

    Keep your response concise, informative, and engaging.
    Write in a natural tone, as if recommending a story to someone
    looking for their next read.
    """


    # Send the prompt to Gemini
    response = gemini_client.models.generate_content(
        model="gemini-3.8-flash",
        contents=prompt
    )

    return response.text.strip()


# ==========================================
# 6. HOMEPAGE BANNER
# ==========================================

st.markdown("""
<div class="site-banner">
    <h1>Archive of Elsewhere</h1>
    <p>A place for stories waiting to be discovered.</p>
</div>
""", unsafe_allow_html=True)


# ==========================================
# 7. INTRODUCTION
# ==========================================

st.markdown("""
<h2>Find your next read.</h2>

<p style="font-size: 16px; line-height: 1.6;">
Feeling like reading fanfiction but don't have any
title in mind? Tell us what you're in the mood for,
and we'll help you discover something new.
</p>
""", unsafe_allow_html=True)


# ==========================================
# 8. USER INPUT
# ==========================================

st.subheader("What are you looking for?")

characters = st.text_input(
    "Characters or ships",
    placeholder="e.g. Harry Potter, Draco Malfoy, Harry/Draco"
)

keywords = st.text_input(
    "Themes, tropes, or keywords",
    placeholder="e.g. enemies to lovers, slow burn, angst, flowers"
)

additional_clues = st.text_area(
    "Additional description",
    placeholder="e.g. A story where Harry receives mysterious letters from Draco..."
)

# ==========================================
# 9. SEARCH AND GEMINI ANALYSIS
# ==========================================

if st.button("🔍 Find my fic"):

    # Check whether the user entered any clues
    if (
        not characters.strip()
        and not keywords.strip()
        and not additional_clues.strip()
    ):

        st.warning("Please enter at least one search clue!")

    else:

        # Combine additional clues with keywords
        search_keywords = keywords

        if additional_clues.strip():

            search_keywords = (
                search_keywords + " " + additional_clues
            ).strip()

        # Prepare the user's clues for Gemini
        user_clues = f"""
Characters or ships: {characters}

Keywords: {keywords}

Additional clues: {additional_clues}
"""

        # ==========================================
        # STEP 1: SEARCH AO3 WITH TAVILY
        # ==========================================

        with st.spinner("Searching AO3 with Tavily..."):

            try:

                results = search_ao3(
                    characters.strip(),
                    search_keywords.strip()
                )

                # Filter out explicit-content results by default
                results = filter_explicit_results(results, user_clues)

            except Exception as e:

                st.error(f"Tavily search error: {e}")
                results = []

        # Check whether any results were found
        if len(results) == 0:

            st.warning(
                "No results found. Try different keywords or character names."
            )

        else:

            # Keep only the five highest-ranked candidates
            results = results[:5]

            st.markdown(
                f"""
                <div style="
                    background-color: #fff0f0;
                    border: 1px solid #990000;
                    border-radius: 8px;
                    padding: 12px 16px;
                    color: #660000;
                    font-size: 17px;
                    font-weight: 600;
                    margin-bottom: 20px;
                ">
                    Found {len(results)} potential candidates!
                </div>
                """,
                unsafe_allow_html=True
            )

            # ==========================================
            # STEP 2: ANALYSE CANDIDATES WITH GEMINI
            # ==========================================

            st.subheader("✨ Our Own Analysis")

            # Store all analysed results
            analysed_results = []

            # Create a progress bar
            progress_bar = st.progress(0)

            # Analyse each candidate
            for index, result in enumerate(results):

                with st.spinner(
                    f"Our team is reviewing candidate {index + 1} of {len(results)}..."
                ):

                    # Copy the original result
                    result_copy = result.copy()

                    try:

                        # Generate a summary using Gemini
                        summary = summarize_fic(
                            result,
                            user_clues
                        )

                    except Exception as e:

                        # Show which candidate failed and why
                        title = result.get(
                            "title",
                            "Unknown title"
                        )

                        st.markdown(
                            f"""
                            <div style="
                                background-color: #990000;
                                border: 1px solid #660000;
                                border-radius: 8px;
                                padding: 12px 16px;
                                color: #ffffff;
                                font-size: 16px;
                                font-weight: 600;
                                margin-bottom: 10px;
                                overflow-wrap: anywhere;
                            ">
                                Gemini error on candidate {index + 1}: {title}
                            </div>
                            """,
                            unsafe_allow_html=True
                        )

                        st.code(
                            f"{type(e).__name__}: {e}"
                        )

                        summary = (
                            "Uhhh, sorry! We cannot give you an analysis right now ;-;"
                        )

                    # Save Gemini's response
                    result_copy["Gemini Summary"] = summary

                    # Add the result to the analysed list
                    analysed_results.append(result_copy)

                # Update progress after each candidate
                progress_bar.progress(
                    (index + 1) / len(results)
                )

            # ==========================================
            # STEP 3: DISPLAY SUGGESTED READS
            # ==========================================

            # This section runs AFTER all candidates are analysed
            st.markdown("## Suggested reads")

            st.write(
                "Here are some stories you might enjoy."
            )

            # Display every analysed result
            for result in analysed_results:

                title = result.get(
                    "title",
                    "Untitled"
                )

                url = result.get(
                    "url",
                    ""
                )

                summary = result.get(
                    "Gemini Summary",
                    "Uhhh, sorry! We cannot give you an analysis right now ;-;"
                )

                with st.container(border=True):

                    st.markdown(f"### {title}")

                    st.caption("Potential match")

                    st.markdown("**Brief Analysis**")

                    st.write(summary)

                    if url:

                        st.link_button(
                            "Read on AO3 ↗",
                            url
                        )

            
            # ==========================================
            # STEP 4: DISPLAY A CLEAN RESULTS TABLE
            # ==========================================

            st.subheader("Your search")

            # Put the user's prompts together in one readable row
            search_prompt_parts = []

            if characters.strip():
                search_prompt_parts.append(f"Characters or ships: {characters.strip()}")

            if keywords.strip():
                search_prompt_parts.append(f"Themes, tropes, or keywords: {keywords.strip()}")

            if additional_clues.strip():
                search_prompt_parts.append(f"Additional description: {additional_clues.strip()}")

            full_search_prompt = " | ".join(search_prompt_parts)

            # Show the prompt in its own small table row
            prompt_df = pd.DataFrame({
                "Search prompt": [
                    f"Characters or ships: {characters}",
                    f"Themes, tropes, or keywords: {keywords}",
                    f"Additional description: {additional_clues}"
                ]
            })

            styled_prompt_df = prompt_df.style.set_properties(**{
                "background-color": "#fff5f5",
                "color": "#333333",
                "border-color": "#ead3d6",
                "white-space": "normal"
            }).set_table_styles([
                {
                    "selector": "th",
                    "props": [
                        ("background-color", "#f2dfe2"),
                        ("color", "#78202b"),
                        ("font-weight", "bold"),
                        ("border-color", "#ead3d6")
                    ]
                },
                {
                    "selector": "td",
                    "props": [
                        ("border-color", "#ead3d6"),
                        ("white-space", "normal"),
                        ("max-width", "800px")
                    ]
                }
            ])

            st.table(styled_prompt_df)

            # Prepare a compact table containing only the useful fic details
            st.subheader("Suggested fics")

            results_df = pd.DataFrame(analysed_results).reindex(columns=[
                "title",
                "url",
                "Gemini Summary"
            ])

            results_df = results_df.rename(columns={
                "title": "Title",
                "url": "AO3 Link",
                "Gemini Summary": "Brief Analysis"
            })

            # Shorten long summaries for the on-page table only
            display_df = results_df.copy()

            def shorten_text(value, limit):
                value = str(value or "")
                if len(value) > limit:
                    return value[:limit].rsplit(" ", 1)[0] + "..."
                return value

            display_df["Title"] = display_df["Title"].apply(
                lambda value: shorten_text(value, 65)
            )

            display_df["Brief Analysis"] = display_df["Brief Analysis"].apply(
                lambda value: shorten_text(value, 180)
            )

            # Keep AO3 links compact by showing the work URL without extra path details
            display_df["AO3 Link"] = display_df["AO3 Link"].apply(
                lambda value: re.sub(
                    r"^(https?://(?:www\.)?archiveofourown\.org/works/\d+).*$",
                    r"\1",
                    str(value or "")
                )
            )

            # Style the compact results table
            styled_results_df = display_df.style.set_properties(**{
                "background-color": "#fff5f5",
                "color": "#333333",
                "border-color": "#ead3d6",
                "white-space": "normal"
            }).set_table_styles([
                {
                    "selector": "th",
                    "props": [
                        ("background-color", "#f2dfe2"),
                        ("color", "#78202b"),
                        ("font-weight", "bold"),
                        ("border-color", "#ead3d6")
                    ]
                },
                {
                    "selector": "td",
                    "props": [
                        ("border-color", "#ead3d6"),
                        ("white-space", "normal")
                    ]
                }
            ])

            st.table(styled_results_df)


            # ==========================================
            # STEP 5: DOWNLOAD RESULTS
            # ==========================================

            # Keep the full Gemini summaries and original prompts in the CSV
            download_df = results_df.copy()

            csv = download_df.to_csv(index=False).encode("utf-8-sig")

            st.download_button(
                label="📥 Download results as CSV",
                data=csv,
                file_name="archive_of_elsewhere_results.csv",
                mime="text/csv"
            )

# ==========================================
# 10. FOOTER
# ==========================================

st.markdown("""
<div class="site-footer">
    Archive of Elsewhere · An independent fan-made project
    <br>
    Not affiliated with Archive of Our Own.
</div>
""", unsafe_allow_html=True)

st.markdown(
    """
    <div style="text-align: center; color: #888888; font-size: 12px; margin-top: 8px;">
        Created by Premyuda Thamdee<br>
        Faculty of Arts, Chulalongkorn University
    </div>
    """,
    unsafe_allow_html=True
)
