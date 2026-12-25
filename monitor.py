import subprocess

commands = {"CPU and Running Processes" : "top -b -n -1",
            "Memory Usage":"free -h",
            "Disk usage":"df -h",
            "Running Processes":"ps aux",
            "System Uptime":"uptime",
            "CPU cores":"nproc"
}
print("system monitoring report")

for title ,command in commands.items():
     print(f"\n{title}")
     
     result=subprocess.run(
         command.split(),
         capture_output=True,
         text=True
     )
     print(result.stdout)
print("monitoring completed")
