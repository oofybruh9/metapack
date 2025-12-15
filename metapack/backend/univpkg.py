#! /usr/bin/env python3
import subprocess, os

class UniversalPackageManager:
    name = "unknown"

    def install(self, pkgs): ...
    def remove(self, pkgs): ...
    def update(self): ...
    def search(self, query): ...

class FlatpakUser(UniversalPackageManager):
    name = "flatpak"

    def install(self, pkgs):
        for pkg in pkgs:
            subprocess.run(["flatpak", "install", "--user", pkg])

    def remove(self, pkgs):
        for pkg in pkgs:
            subprocess.run(["flatpak", "uninstall", "--user", pkg])

    def update(self):
        subprocess.run(["flatpak", "update", "--user"])

    def search(self, query):
        result = subprocess.run(["flatpak", "search", query], capture_output=True, text=True)
        print(result.stdout)

class FlatpakSystem(UniversalPackageManager):
    name = "flatpak-system"

    def install(self, pkgs):
        for pkg in pkgs:
            subprocess.run(["flatpak", "install", "--system", pkg])

    def remove(self, pkgs):
        for pkg in pkgs:
            subprocess.run(["flatpak", "uninstall", "--system", pkg])

    def update(self):
        subprocess.run(["flatpak", "update", "--system"])

    def search(self, query):
        result = subprocess.run(["flatpak", "search", query], capture_output=True, text=True)
        print(result.stdout)

class Snap(UniversalPackageManager):
    name = "snap"

    def install(self, pkgs):
        for pkg in pkgs:
            subprocess.run(["snap", "install", pkg])

    def remove(self, pkgs):
        for pkg in pkgs:
            subprocess.run(["snap", "remove", pkg])

    def update(self):
        subprocess.run(["snap", "refresh"])

    def search(self, query):
        result = subprocess.run(["snap", "find", query], capture_output=True, text=True)
        print(result.stdout)

class AppImage(UniversalPackageManager):
    name = "appimage"

    def install(self, pkgs):
        for pkg in pkgs:
            subprocess.run(["chmod", "+x", pkg])
            subprocess.run([pkg])

    def remove(self, pkgs):
        for pkg in pkgs:
            subprocess.run(["rm", "-rf", pkg])

    def update(self):
        pass

    def search(self, query):
        print("AppImage does not support search functionality")

class Docker(UniversalPackageManager):
    name = "docker"

    def install(self, pkgs):
        for pkg in pkgs:
            subprocess.run(["docker", "pull", pkg])

    def remove(self, pkgs):
        for pkg in pkgs:
            subprocess.run(["docker", "rmi", pkg])

    def update(self):
        pass

    def search(self, query):
        result = subprocess.run(["docker", "search", query], capture_output=True, text=True)
        print(result.stdout)

def detect_avalable_package_managers():
    available_managers = []
    if os.path.exists("/usr/bin/flatpak"):
        available_managers.append(FlatpakUser())
        available_managers.append(FlatpakSystem())
    if os.path.exists("/usr/bin/snap"):
        available_managers.append(Snap())
    if os.path.exists("/usr/bin/docker"):
        available_managers.append(Docker())
    return available_managers

if __name__ == "__main__":
    available_managers = detect_avalable_package_managers()
    for manager in available_managers:
        print(f"Detected package manager: {manager.name}")
    # Example usage
    
