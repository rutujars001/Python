import psutil 
import platform
# psutil -> process utility, contains the information about the processes
#platform -> Information about Operating system

print("Processor: ", platform.processor())
print("Architecture: ", platform.machine())

print("Physical Cores: ", psutil.cpu_count(logical=False))
print("Logical Cores: ", psutil.cpu_count(logical=True))