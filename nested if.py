data={'satwik':{'status':True,'python':100,'mysql':99,'softskills':80},
      'dileep':{'status':True,'python':80,'mysql':60,'softskills':75},
      'saketh':{'status':False,'python':'none','mysql':'none','softskills':'none'},
      'praveen':{'status':True,'python':33,'mysql':27,'softskills':60}}
user=input("Enter the student name:")
if user in data:
    if data[user]['status']:
        sum=data[user]['python']+data[user]['mysql']+data[user]['softskills']
        avg=sum/3
        if avg>80:
            print(f"congrats {user}\n you got 'A' grade")
        elif avg>60:
            print(f"Better luck {user} !!\nYou got 'B' grade")
        elif avg>40:
            print(f"Need improvement {user}! \nYou got 'C' grade")
        else:
            print(f"{user},failed in the exam.\nBring your parents")
    else:
        print(f"{user} didn't write any exams")


      
