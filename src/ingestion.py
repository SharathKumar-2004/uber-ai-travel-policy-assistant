
from pathlib import Path
import re


# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Policy document directory
POLICY_DIR = BASE_DIR / "data" / "company_policy"


# Map filenames to policy categories
POLICY_TYPES = {
    "travel_policy_india.txt": "travel",
    "travel_policy_us.txt": "travel",
    "airport_policy.txt": "airport",
    "employee_eligibility.txt": "eligibility",
    "expense_policy.txt": "expense",
    "cancellation_policy.txt": "cancellation",
    "approval_policy.txt": "approval"
}


def clean_text(text):

    # Normalize line endings
    text = text.replace("\r\n", "\n")
    text = text.replace("\r", "\n")

    # Remove BOM if present
    text = text.replace("\ufeff", "")

    # Remove unnecessary spaces within lines
    lines = []

    for line in text.split("\n"):
        line = re.sub(r"[ \t]+", " ", line)
        lines.append(line.strip())

    # Preserve headings and paragraph separation
    text = "\n".join(lines)

    # Avoid excessive blank lines
    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip()


def extract_metadata(filename, content):

    country = "Not specified"

    if filename == "travel_policy_india.txt":
        country = "India"

    elif filename == "travel_policy_us.txt":
        country = "United States"

    elif filename in [
        "travel_policy_india.txt",
        "travel_policy_us.txt"
    ]:
        country = "Multiple"

    elif filename == "airport_policy.txt":
        country = "India and United States"

    elif filename == "employee_eligibility.txt":
        country = "India and United States"

    # Extract effective date from document content
    date_match = re.search(
        r"Effective Date:\s*(\d{4}-\d{2}-\d{2})",
        content,
        re.IGNORECASE
    )

    effective_date = (
        date_match.group(1) if date_match else None
    )

    return {
        "source": filename,
        "policy_type": POLICY_TYPES.get(filename, "general"),
        "country": country,
        "effective_date": effective_date
    }


def load_documents():

    documents = []

    if not POLICY_DIR.exists():
        print("Policy directory does not exist!")
        return documents

    files = sorted(POLICY_DIR.glob("*.txt"))

    if not files:
        print("No policy documents found!")
        return documents

    for file_path in files:

        try:
            content = file_path.read_text(encoding="utf-8")

            if not content.strip():
                print(f"Skipping empty document: {file_path.name}")
                continue

            cleaned_content = clean_text(content)

            if not cleaned_content:
                print(f"Skipping document after cleaning: {file_path.name}")
                continue

            metadata = extract_metadata(
                file_path.name,
                cleaned_content
            )

            document = {
                "content": cleaned_content,
                "metadata": metadata
            }

            documents.append(document)

        except UnicodeDecodeError:
            print(f"Encoding error: {file_path.name}")

        except OSError as error:
            print(f"Could not read {file_path.name}: {error}")

    return documents


def display_document_summary(documents):

    print("\nDOCUMENT INGESTION SUMMARY")
    print("-" * 65)

    print(
        f"{'Document':35} {'Characters':12} {'Policy Type'}"
    )

    print("-" * 65)

    for document in documents:

        metadata = document["metadata"]

        print(
            f"{metadata['source']:35} "
            f"{len(document['content']):12} "
            f"{metadata['policy_type']}"
        )

    print("-" * 65)
    print(f"Total documents loaded: {len(documents)}")


if __name__ == "__main__":

    documents = load_documents()

    display_document_summary(documents)
