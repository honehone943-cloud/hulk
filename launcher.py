import subprocess
import os
import sys

def start_launcher():
    # Ensure the binary exists in the current directory
    binary = "./hulk"
    
    if not os.path.exists(binary):
        print("Error: Compiled 'hulk' binary not found.")
        print("Please run: go build -o hulk Hulk.go")
        return

    print("--- Hulk.go Termux Launcher ---")
    
    # User Inputs
    target_url = input("Target URL (e.g., http://example.com): ").strip()
    method = input("Method (GET/POST): ").strip().upper()
    threads = input("Thread Count (HULKMAXPROCS) [Default 15000]: ").strip()
    
    # Default thread count if input is empty
    if not threads:
        threads = "15000"

    # Set the environment variable for the subprocess
    env = os.environ.copy()
    env["HULKMAXPROCS"] = threads

    # Prepare command arguments
    cmd = [binary, "-site", target_url]
    
    if method == "POST":
        post_data = input("Enter POST data: ").strip()
        cmd.extend(["-data", post_data])

    print(f"\n[!] Initializing: {target_url}")
    print(f"[!] Concurrency: {threads} threads\n")

    try:
        # Execute the Go binary
        process = subprocess.Popen(
            cmd,
            env=env,
            stdout=sys.stdout,
            stderr=sys.stderr,
            text=True
        )
        process.wait()
    except KeyboardInterrupt:
        print("\n\n[!] Session interrupted by user.")
    except Exception as e:
        print(f"\n[!] Execution error: {e}")

if __name__ == "__main__":
    start_launcher()
    