#!/usr/bin/env python3
import os
import subprocess
import shutil

# ---------- utils ----------

def run(cmd):
    print(f"$ {' '.join(cmd)}")
    subprocess.run(cmd, check=True)

def read_os_release():
    data = {}
    with open("/etc/os-release") as f:
        for line in f:
            if "=" in line:
                k, v = line.rstrip().split("=", 1)
                data[k] = v.strip('"')
    return data

# ---------- package managers ----------

class PackageManager:
    name = "unknown"

    def install(self, pkgs): ...
    def remove(self, pkgs): ...
    def update(self): ...
    def upgrade(self): ...
    def search(self, query): ...
    def sync(self): ...

# ---- APT ----
class Apt(PackageManager):
    name = "apt"

    def install(self, pkgs):
        run(["sudo", "apt", "install", "-y", *pkgs])

    def remove(self, pkgs):
        run(["sudo", "apt", "remove", "-y", *pkgs])

    def update(self):
        run(["sudo", "apt", "update"])

    def upgrade(self):
        run(["sudo", "apt", "upgrade", "-y"])

    def search(self, query):
        run(["apt", "search", query])

    def sync(self):
        self.update()

# ---- PACMAN ----
class Pacman(PackageManager):
    name = "pacman"

    def install(self, pkgs):
        run(["sudo", "pacman", "-S", "--noconfirm", *pkgs])

    def remove(self, pkgs):
        run(["sudo", "pacman", "-R", "--noconfirm", *pkgs])

    def update(self):
        run(["sudo", "pacman", "-Sy"])

    def upgrade(self):
        run(["sudo", "pacman", "-Syu", "--noconfirm"])

    def search(self, query):
        run(["pacman", "-Ss", query])

    def sync(self):
        self.update()

# ---- DNF ----
class Dnf(PackageManager):
    name = "dnf"

    def install(self, pkgs):
        run(["sudo", "dnf", "install", "-y", *pkgs])

    def remove(self, pkgs):
        run(["sudo", "dnf", "remove", "-y", *pkgs])

    def update(self):
        run(["sudo", "dnf", "check-update"])

    def upgrade(self):
        run(["sudo", "dnf", "upgrade", "-y"])

    def search(self, query):
        run(["dnf", "search", query])

    def sync(self):
        self.update()

# ---- ZYPPER ----
class Zypper(PackageManager):
    name = "zypper"

    def install(self, pkgs):
        run(["sudo", "zypper", "install", "-y", *pkgs])

    def remove(self, pkgs):
        run(["sudo", "zypper", "remove", "-y", *pkgs])

    def update(self):
        run(["sudo", "zypper", "refresh"])

    def upgrade(self):
        run(["sudo", "zypper", "update", "-y"])

    def search(self, query):
        run(["zypper", "search", query])

    def sync(self):
        self.update()

# ---------- detection ----------

def detect_package_manager():
    osr = read_os_release()
    ids = f"{osr.get('ID','')} {osr.get('ID_LIKE','')}".lower()

    if "debian" in ids or "ubuntu" in ids:
        return Apt()
    if "arch" in ids:
        return Pacman()
    if "rhel" in ids or "fedora" in ids:
        return Dnf()
    if "suse" in ids:
        return Zypper()

    # fallback: bin detection
    if shutil.which("apt"):
        return Apt()
    if shutil.which("pacman"):
        return Pacman()
    if shutil.which("dnf"):
        return Dnf()
    if shutil.which("zypper"):
        return Zypper()

    raise RuntimeError("No se pudo detectar un gestor de paquetes compatible")

# ---------- example CLI ----------

if __name__ == "__main__":
    pm = detect_package_manager()
    print(f"🧩 Gestor detectado: {pm.name}")

    # ejemplos:
    # pm.install(["neovim"])
    # pm.remove(["neovim"])
    # pm.search("firefox")
    # pm.sync()
    # pm.upgrade()
