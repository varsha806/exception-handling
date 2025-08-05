try:
    filename=input("enter the filename:")
    file=open(filename,'r')
    number=int(file.readline())
    print("number from file",number)
    file.close()
except FileNotFoundError:
    print("file not exit.....")
except ValueError:
    print("file does not have integer....") 
except:
    print("unknown error.....")       
 