import os
def main():
    user_name = os.environ.get("USER_NAME", "Fatima")
    project_mode = os.environ.get("PROJECT_MODE", "development")
    print("User:", user_name)
    print("Mode:", project_mode)
    open("artifacts/result", "w", encoding="utf-8").write("OK " + user_name)
    open("artifacts/summary", "w").write("Done")
    print("Artifacts created!")
if __name__ == "__main__":
    main()
