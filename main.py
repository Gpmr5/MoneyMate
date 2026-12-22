from database.connection import getConnection


def main():
    print("Welcome to MoneyMate!")

    connection = getConnection()

    print("SQLite database connected successfully!")

    connection.close()


if __name__ == "__main__":
    main()