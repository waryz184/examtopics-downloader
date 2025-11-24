import os
import subprocess
import sys
import shutil

def parse_url(url):
    """
    Parses the URL to extract provider and exam name.
    Expected format: https://www.examtopics.com/exams/<provider>/<exam-name>/
    """
    try:
        # Remove trailing slash if present
        if url.endswith('/'):
            url = url[:-1]
        
        parts = url.split('/')
        # parts example: ['https:', '', 'www.examtopics.com', 'exams', 'google', 'adwords-fundamentals']
        if len(parts) >= 6:
            return parts[-2], parts[-1] # provider, search
    except Exception:
        pass
    return None, None

def run_command(command, interactive=False):
    """Runs a shell command."""
    try:
        if interactive:
            # For interactive docker run, we need to connect stdin/stdout/stderr
            return subprocess.call(command, shell=True)
        else:
            result = subprocess.run(command, shell=True, check=False, capture_output=True, text=True)
            return result.returncode
    except Exception as e:
        print(f"Error running command: {e}")
        return 1

def main():
    print("===============================================")
    print("   ExamTopics Downloader - Docker Assistant")
    print("===============================================")
    print("")

    # Check if docker is available
    if shutil.which("docker") is None:
        print("❌ Error: Docker is not installed or not in your PATH.")
        sys.exit(1)

    user_input = input("Enter the certification link or name (e.g., devops): ").strip()

    provider = "google" # Default
    search = ""

    if user_input.startswith("http"):
        print("✅ URL detected.")
        extracted_provider, extracted_search = parse_url(user_input)
        
        if extracted_provider and extracted_search:
            provider = extracted_provider
            search = extracted_search
            print(f"   Provider : {provider}")
            print(f"   Exam     : {search}")
        else:
            print("⚠️  Could not extract provider or exam name from URL.")
            print("Expected format: https://www.examtopics.com/exams/<provider>/<exam-name>/")
            p_input = input("Enter provider [default: google]: ").strip()
            if p_input:
                provider = p_input
            search = input("Enter search term: ").strip()
    else:
        search = user_input
        p_input = input("Enter provider [default: google]: ").strip()
        if p_input:
            provider = p_input

    if not search:
        print("❌ Error: Search term cannot be empty.")
        sys.exit(1)

    output_file = f"{search}_output.md"
    links_file = f"{search}_links.txt"

    print("")
    print("🚀 Starting Docker container...")
    print("-----------------------------------")

    # Remove existing container if it exists
    subprocess.run("docker rm -f examtopics-downloader", shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    # Run container
    # Using shell=True for compatibility, constructing the command string carefully
    docker_cmd = (
        f"docker run -it "
        f"--name examtopics-downloader "
        f"ghcr.io/thatonecodes/examtopics-downloader:latest "
        f"-p \"{provider}\" -s \"{search}\" "
        f"-save-links -o \"output.md\" "
        f"-no-cache"
    )
    
    exit_code = run_command(docker_cmd, interactive=True)

    if exit_code != 0:
        print("")
        print("❌ An error occurred during Docker execution.")
        print("Cleaning up...")
        subprocess.run("docker rm examtopics-downloader", shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        sys.exit(exit_code)

    print("")
    print("📥 Retrieving files...")

    # Copy files
    # We use subprocess for docker cp as it's a docker command, not a system file copy
    cp_output_cmd = f"docker cp examtopics-downloader:/app/output.md \"{output_file}\""
    if run_command(cp_output_cmd) == 0:
        print(f"✅ File saved: {output_file}")
    else:
        print("⚠️  output.md not found in container.")

    cp_links_cmd = f"docker cp examtopics-downloader:/app/saved-links.txt \"{links_file}\""
    if run_command(cp_links_cmd) == 0:
        print(f"✅ File saved: {links_file}")

    # Cleanup
    print("🧹 Cleaning up container...")
    subprocess.run("docker rm examtopics-downloader", shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    print("")
    print("✨ Done!")

if __name__ == "__main__":
    main()
