import multiprocessing


def startJarvis():
    print("Process 1 Starting...")
    from main import start
    start()


def listenHotword():
    print("Process 2 Starting...")
    from backend.feature import hotword
    hotword()


if __name__ == '__main__':

    process1 = multiprocessing.Process(target=startJarvis)
    process2 = multiprocessing.Process(target=listenHotword)

    process1.start()
    process2.start()

    try:
        process1.join()

    except KeyboardInterrupt:
        print("Stopping Jarvis...")

    finally:
        if process1.is_alive():
            process1.terminate()
            process1.join()

        if process2.is_alive():
            process2.terminate()
            process2.join()

        print("System terminated.")