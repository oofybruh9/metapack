class FunnyMode:
    help_text = "metapack: stupid package manager for stupid people"
    command_text = "what to do, duh"
    direct_text = "i wanna TALK to this backend bro"
    backend_text = "who do i talk to :c"
    confirm_text = "i'm sure, i'm sure"
    break_packages_text = "JESUS TAKE THE WHEEEEEEEEEEEEEEEEEEEEEEL (no offense to Jesus or any religion)"
    package_text = "package you want to order"

class GenZMode:
    help_text = "metapack: sigma package manager for sigma 6 7 people"
    command_text = "what you tryna do"
    direct_text = "i wanna use this backend fr fr"
    backend_text = "who do i talk to bro"
    confirm_text = "idgaf js do it alr?"
    break_packages_text = "kill my system, chatgpt"
    package_text = "package u wanna fetch"

class LowercaseMode:
    help_text = "metapack: simple package manager for simple people"
    command_text = "what to do"
    direct_text = "i want to use this backend"
    backend_text = "who do i talk to"
    confirm_text = "i'm sure"
    break_packages_text = "break my system"
    package_text = "package i want to manage"

class NormalMode:
    help_text = "metapack: A bauh-like Package Management Tool"
    command_text = "The action to be used"
    direct_text = "Use a specific backend directly"
    backend_text = "The backend to be used"
    confirm_text = "Confirm all actions"
    break_packages_text = "Allow broken packages and broken system"
    package_text = "Package to be managed"

def get_mode_texts(genz, funny, lowercase):
    if genz:
        return GenZMode
    elif funny:
        return FunnyMode
    elif lowercase:
        return LowercaseMode
    else:
        return NormalMode