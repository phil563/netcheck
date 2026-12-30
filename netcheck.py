import subprocess
import platform

def ping_host(ip):
    system = platform.system().lower()
    count_flag = "-n" if system == "windows" else "-c"
    print(f"\nPinging {ip}...")
    try:
        result = subprocess.run(
            ["ping", count_flag, "4", ip],
            capture_output=True,
            text=True
        )
    except FileNotFoundError:
        print("Error: 'ping' command not found on this system.")
        print("On Linux, install it with: sudo apt-get install -y iputils-ping")
        return
    if result.returncode == 0:
        print(f"Host {ip} is ONLINE")
        print(result.stdout)
    else:
        print(f"Host {ip} is OFFLINE or unreachable")

def explain_mac_vs_ip():
    print("\n--- MAC vs IP ---")
    print("IP Address: Identifies the device on the network (who it is)")
    print("MAC Address: Identifies the network card hardware (where it is locally)")
    print("On a local network, devices talk directly using MAC addresses.")
    print("Across networks, a router/gateway is needed.")

def main():
    print("Welcome to NetCheck")
    print("1. Ping a host")
    print("2. Learn MAC vs IP")
    choice = input("\nChoose an option (1 or 2): ")
    if choice == "1":
        ip = input("Enter IP address to ping (e.g. 127.0.0.1): ")
        ping_host(ip)
    elif choice == "2":
        explain_mac_vs_ip()
    else:
        print("Invalid choice")

if __name__ == "__main__":
    main()