"""
WARNING:

Please make sure you install the bot dependencies with `pip install --upgrade -r requirements.txt`
in order to get all the dependencies on your Python environment.

Also, if you are using PyCharm or another IDE, make sure that you use the SAME Python interpreter
as your IDE.

If you get an error like:
```
ModuleNotFoundError: No module named 'botcity'
```

This means that you are likely using a different Python interpreter than the one used to install the dependencies.
To fix this, you can either:
- Use the same interpreter as your IDE and install your bot with `pip install --upgrade -r requirements.txt`
- Use the same interpreter as the one used to install the bot (`pip install --upgrade -r requirements.txt`)

Please refer to the documentation for more information at
https://documentation.botcity.dev/tutorials/python-automations/desktop/
"""

# Import for the Desktop Bot
from botcity.core import DesktopBot

# Import for integration with BotCity Maestro SDK
from botcity.maestro import *

# Disable errors if we are not connected to Maestro
BotMaestroSDK.RAISE_NOT_CONNECTED = False


def main():
    # Runner passes the server url, the id of the task being executed,
    # the access token and the parameters that this task receives (when applicable).
    maestro = BotMaestroSDK.from_sys_args()
    ## Fetch the BotExecution with details from the task, including parameters
    execution = maestro.get_execution()

    print(f"Task ID is: {execution.task_id}")
    print(f"Task Parameters are: {execution.parameters}")

    bot = DesktopBot()

    # Implement here your logic...# Searching for element 'barra_pesquisa'

    bot.execute("notepad.exe")
    bot.wait(1000)

    bot.paste("Este e um teste de automacao com BotCity.")

    bot.control_s()

    # Searching for element 'barra_pesquisa'
    if not bot.find("barra_pesquisa", matching=0.97, waiting_time=10000):
        not_found("barra_pesquisa")
    bot.click_relative(327, 21)

    bot.paste(r"C:\BotProjectsTest\teste")  # Seu caminho para salvar o arquivo
    bot.enter()
    bot.wait(1000)

    # Searching for element 'nome_arquivo'
    if not bot.find("nome_arquivo", matching=0.97, waiting_time=10000):
        not_found("nome_arquivo")
    bot.click_relative(110, 9)

    bot.control_a()
    bot.backspace()

    bot.paste("teste.txt")

    bot.enter()

    # Uncomment to mark this task as finished on BotMaestro
    maestro.finish_task(
        task_id=execution.task_id,
        status=AutomationTaskFinishStatus.SUCCESS,
        message="Task Finished OK.",
        total_items=0,
        processed_items=0,
        failed_items=0,
    )


def not_found(label):
    print(f"Element not found: {label}")


if __name__ == "__main__":
    main()
