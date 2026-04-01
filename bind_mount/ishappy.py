def isHappy(n):
  cycle = set()

  while n != 1 and n not in cycle:
    cycle.add(n)
    n = sum(int(i)**2 for i in str(n))

  if n == 1:
    return True

  else:
    return False
  
if __name__ == "__main__":
  sample0_output = isHappy(19)
  sample1_output = isHappy(2)
  
  with open("/app/bind_mount/output.txt", "w") as f:
    f.write(f"19: {sample0_output}\n")
    f.write(f"2: {sample1_output}\n")
  
  print("Results saved to /app/bind_mount/output.txt")