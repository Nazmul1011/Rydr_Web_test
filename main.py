# main.py
"""
Main runner script for automated website testing.
Runs: click test, dropdown test, footer links test, responsiveness test.
Edit the base_url variable below to test a different website.
"""

# import subprocess

# # 🔧 Change this to test a different website
# BASE_URL = "https://rydr-web.miicon.net"

# # Pass this URL to each script
# env = {"BASE_URL": BASE_URL}

# print("🚀 Starting full website test for:", BASE_URL)

# # Run each script one by one
# try:
#     print("\n▶ Running button click test...")
#     subprocess.run(["python", "click.py"], env=env, check=True)

#     print("\n▶ Running dropdown (FAQ) test...")
#     subprocess.run(["python", "dropdown.py"], env=env, check=True)

#     print("\n▶ Running footer link test...")
#     subprocess.run(["python", "footer.py"], env=env, check=True)

#     print("\n▶ Running responsiveness screenshot test...")
#     subprocess.run(["python", "responsiveness.py"], env=env, check=True)

# except subprocess.CalledProcessError as e:
#     print("❌ Error running one of the tests:", e)

# print("\n✅ All tests attempted.")



# main.py
import subprocess
import sys
import config

def run_test(script_name, description):
    print(f"\nRunning {description}...")
    try:
        subprocess.run([sys.executable, script_name], check=True)
        print(f" {description} test completed.")
    except subprocess.CalledProcessError as e:
        print(f"Error running {description}: {e}")

if __name__ == "__main__":
    print(f" Starting full website test for: {config.BASE_URL}")

    # Run each test file one by one
    run_test("click.py", "button click")
    run_test("dropdown.py", "dropdown")
    run_test("footer.py", "footer link")
    run_test("responsiveness.py", "responsiveness")

    print("\n All tests attempted.")