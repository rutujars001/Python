import threading

def Demo():
    print("Inside Demo: ", threading.get_ident())

def Hello():
    print("Inside Hello: ", threading.get_ident())

def main():
    print("Inside Main: ", threading.get_ident()) #get_ident -> unique thread number for the individual thread
    # the current id is for the main thread, coz we only have main thread.

    t1 = threading.Thread(target=Demo)

    t2 = threading.Thread(target=Hello)

    t1.start()
    t2.start()

if __name__ == "__main__":
    main()