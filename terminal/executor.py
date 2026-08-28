import subprocess


def get_parent_branch_from_reflog():
    # The git command to get the parent branch from the reflog
    command = '''git reflog show --pretty='%gs' | grep -m 1 'checkout: moving from' | sed 's/.*checkout: moving from \\([^ ]*\\).*/\\1/' '''
    
    # Run the command
    result = run_zsh_command(command)
    
    # Return the parsed parent branch name or an error message
    if result["exit_code"] == 0 and result["stdout"]:
        return result["stdout"]
    else:
        return f"Error: {result['stderr']}"


def build_zsh_command(command, venv_path=None):
    """
    Build the zsh command as a list, reusing the same logic
    for both blocking and non-blocking execution.
    """
    if venv_path:
        base_command = f"source {venv_path}/bin/activate && source $HOME/.zshrc"
    else:
        base_command = "source $HOME/.zshrc"
    full_command = f"{base_command} && {command}"
    print(f"{full_command = }")
    return ["zsh", "-ic", full_command]


def run_zsh_command(command, venv_path=None, cwd=None):
    """
    Blocking execution using subprocess.run.
    """
    full_cmd = build_zsh_command(command, venv_path)
    result = subprocess.run(
        full_cmd,
        capture_output=True,
        text=True,
        cwd=cwd
    )
    return {
        "stdout": result.stdout.strip(),
        "stderr": result.stderr,
        "exit_code": result.returncode,
    }


def run_zsh_command_async(command, venv_path=None, cwd=None):
    """
    Asynchronous execution using subprocess.Popen.
    Returns the Popen process object.
    """
    full_cmd = build_zsh_command(command, venv_path)
    process = subprocess.Popen(
        full_cmd,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        cwd=cwd
    )
    return process
