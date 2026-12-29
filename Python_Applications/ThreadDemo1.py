import threading

def main():
    print("Inside Main: ", threading.get_ident()) #get_ident -> unique thread number for the individual thread
    # the current id is for the main thread, coz we only have main thread.

if __name__ == "__main__":
    main()