from terminal.executor import run_zsh_command


def parse_op_output(output):
    lines = output.strip().split('\n')
    data = {}
    fields = {}
    current_field = None

    for line in lines:
        if ': ' in line:
            key, value = map(str.strip, line.split(': ', 1))
            if key == 'Fields':
                current_field = 'Fields'
            elif current_field == 'Fields':
                field_key, field_value = key.split()
                fields[field_key] = field_value
            else:
                data[key] = value
        elif current_field == 'Fields' and line.strip():
            field_key, field_value = line.strip().split()
            fields[field_key] = field_value
    
    if fields:
        data['Fields'] = fields
        
    return data


def get_github_token():

    # command = "get_item_data github_automation"
    command = "get_item_data GitHub"
    result = run_zsh_command(command)["stdout"]

    parsed = parse_op_output(result)


    return parsed["Token"]


def get_openai_credential():
    command = 'get_item_data "4vwi4dvmfzh6rg4wafcw6gttnq" "TypE Devs"'
    # command = 'get_1p "Azure-AI"'
    result = run_zsh_command(command)["stdout"]
    parsed = parse_op_output(result)

    return parsed["credencial"]


def get_langchain_credential():
    command = 'get_item_data "langchain"'
    result = run_zsh_command(command)["stdout"]
    parsed = parse_op_output(result)

    return parsed["credencial"]


def get_secret_data(item_name, vault_name=None):
    if vault_name:
        command = f'get_item_data "{item_name}" "{vault_name}"'
    else:
        command = f'get_item_data "{item_name}"'
    result = run_zsh_command(command)["stdout"]
    parsed = parse_op_output(result)

    return parsed

if __name__ == "__main__":
    item_name = "Azure-AI"
    print(get_secret_data(item_name))
