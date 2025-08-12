import subprocess

def ask_ollama_for_aws_cli(natural_text):
    prompt = f"Translate this into a single AWS CLI command:\n'{natural_text}'\nRespond ONLY with the command."

    try:
        result = subprocess.run(
            ["ollama", "run", "llama3:latest", "--prompt", prompt],
            capture_output=True,
            text=True,
            timeout=30
        )
        if result.returncode == 0:
            command = result.stdout.strip()
            return command
        else:
            print(f"Ollama error: {result.stderr}")
            return None
    except Exception as e:
        print(f"Failed to run Ollama: {e}")
        return None

def run_aws_cli(command):
    try:
        cmd_list = command.split()
        result = subprocess.run(cmd_list, capture_output=True, text=True)
        if result.returncode == 0:
            print(f"Output:\n{result.stdout}")
        else:
            print(f"Error:\n{result.stderr}")
    except Exception as e:
        print(f"Failed to run command: {e}")

def main():
    user_command = input("Enter an AWS task in natural language: ")
    aws_cli_command = ask_ollama_for_aws_cli(user_command)
    if aws_cli_command:
        print(f"AI-generated AWS CLI command: {aws_cli_command}")
        confirm = input("Run this command? (yes/no): ")
        if confirm.lower() == "yes":
            run_aws_cli(aws_cli_command)
        else:
            print("Command not run.")
    else:
        print("No command generated.")

if __name__ == "__main__":
    main()
