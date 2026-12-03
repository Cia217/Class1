camera= 1 
microphone= 2
storage=4
approved_apps= ["coding app", "math app", "reading app", "science app"]
restricted_apps= ["gaming app", "shopping app", "social media app"]

app_name= input("Enter app name:").lower()

student_age= 14
if type(student_age) is int:
    print("The student age is stored as a number")
if type(student_age) is not str:
    print("The student age is not stored as text")

if "coding app"in approved_apps:
    print("App is an approved student app!")
else:
    print("App is not an approvedbstudent app")  

if "coding app" not in restricted_apps:
    print("The app is not in the restricted list")
else:
    print("Access denied because the app is restrcted!")    

student_permissions= camera | microphone    
if student_permissions & camera:
    print("Camera permission: Enabled")
if student_permissions & microphone:
    print("Microphone permission: Enabled")
if student_permissions & storage:
    print("Storage permission: Enabled")
else:
    print("Storage permission: Disabled")

print("After left shift:",bin(camera << 1))                
print("After right shift:",bin(storage >> 1))

if "coding app" in approved_apps and "coding app not in restricted_app":
    print("Access granted to", "coding app")
else:
    print("Access denied to", "coding app")