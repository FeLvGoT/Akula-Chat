
import os
import mariadb
from dotenv import load_dotenv
from database import get_db_connection

try:
    # Izveido savienojumu ar datubazi
    connection = get_db_connection()

    print("Veiksmigi izveidots savienojums ar MariaDB!")

    # Parbauda datubazes nosaukumu
    cursor = connection.cursor()
    cursor.execute("SELECT DATABASE()")

    result = cursor.fetchone()
    print("Izmantota datubaze:", result[0])

    # Aizver savienojumu
    cursor.close()
    connection.close()

    print("Datubazes savienojums ir aizverts.")

except Exception as error:
    print("Kluda, piesledzoties datubazei:", error)
