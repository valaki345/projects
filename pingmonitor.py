import subprocess
import time
while True:
 valasz = subprocess.run(["ping", "-n", "1", "8.8.8.8"], capture_output=True, text=True, timeout=10)
 teljesszoveg = valasz.stdout
 print(teljesszoveg)
 if "TTL=" in valasz.stdout:
     print("A gép online")
 else:
     print("A gép offline")    
 time.sleep(5)    