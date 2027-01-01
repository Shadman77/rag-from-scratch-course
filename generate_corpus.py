import os
import wikipedia

def sanitize_filename(filename: str) -> str:
    """Sanitize a filename by replacing spaces with underscores and removing special characters."""
    import re

    # Replace spaces with underscores
    sanitized = filename.replace(" ", "_")
    # Remove special characters (keep alphanumeric, underscores, and hyphens)
    sanitized = re.sub(r"[^a-zA-Z0-9_\-]", "", sanitized)
    return sanitized


def generate_corpus(search_term: str = "human rights", num_of_articles: int = 1000, output_dir: str = "all_articles") -> None:
    """Generate a corpus of text files based on search terms."""

    # Create output directory if it doesn't exist, base directory will be output
    os.makedirs(os.path.join("output", output_dir), exist_ok=True)

    # Search wikipedia for search
    search_results = wikipedia.search(search_term, results=num_of_articles)

    # Loop through the search results and save each article and save to articles array and save all files
    articles = []
    skipped = 0
    for i, title in enumerate(search_results):
        sanitized_title = sanitize_filename(title)
        file_path = os.path.join("output", output_dir, f"{sanitized_title}.txt")

        if os.path.exists(file_path):
            skipped += 1
            print(f"Skipping already saved article {i + 1}/{len(search_results)}: {title}")
            continue

        try:
            # Get the page content
            page = wikipedia.page(title)
            content = page.content

            # Append to the array
            articles.append({"title": title, "content": content})

            # Save the content to a text file
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(content)


            # Print progress
            print(f"Saved article {i + 1}/{len(search_results)}: {title}")
            

        except Exception as e:
            print(f"Error processing article '{title}': {e}")


    print(
        f"Saved {len(articles)} new articles, skipped {skipped} existing articles, "
        f"in '{os.path.join('output', output_dir)}'."
    )
