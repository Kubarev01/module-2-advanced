import time


class DataBaseConnection():
    def __enter__(self):
        print('Connecting to database')
        time.sleep(2)
        return 'Connection'

    def __exit__(self, exc_type, exc_val, exc_tb):
        print('Closing database connection')
        time.sleep(2)
        print(exc_type, exc_val, exc_tb)

def main():
    with DataBaseConnection() as connection:
        print(connection)

if __name__ == '__main__':
    main()