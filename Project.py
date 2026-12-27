import mysql.connector
import customtkinter as ctk
from tkinter import messagebox
from datetime import datetime

# =====================================================
# GUI SETTINGS
# =====================================================
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

# =====================================================
# DATABASE CONNECTION
# =====================================================
def connect_to_db():

    try:

        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="306012",
            database="VehicleManagementDB"
        )

        conn.autocommit = True

        return conn

    except mysql.connector.Error as e:

        messagebox.showerror(
            "Database Error",
            str(e)
        )

        return None


# =====================================================
# RESULT BOX FUNCTION
# =====================================================
def display_results(title, records, columns=None):

    result_textbox.configure(state="normal")

    result_textbox.delete("1.0", "end")

    result_textbox.insert(
        "end",
        f"\n===== {title} =====\n\n"
    )

    if not records:

        result_textbox.insert(
            "end",
            "No Data Found"
        )

    else:

        for row in records:

            if columns:

                for col, value in zip(columns, row):

                    result_textbox.insert(
                        "end",
                        f"{col}: {value}\n"
                    )

                result_textbox.insert(
                    "end",
                    "----------------------------------------\n"
                )

            else:

                result_textbox.insert(
                    "end",
                    f"{row}\n"
                )

    result_textbox.configure(state="disabled")


# =====================================================
# SHOW VEHICLES
# =====================================================
def show_vehicles():

    conn = connect_to_db()

    if not conn:
        return

    cursor = conn.cursor()

    query = """
    SELECT * FROM Vehicles
    """

    cursor.execute(query)

    records = cursor.fetchall()

    columns = [
        "Vehicle ID",
        "Plate Number",
        "Brand",
        "Model",
        "Year"
    ]

    display_results(
        "Vehicles",
        records,
        columns
    )

    conn.close()


# =====================================================
# SHOW OWNERS
# =====================================================
def show_owners():

    conn = connect_to_db()

    if not conn:
        return

    cursor = conn.cursor()

    query = """
    SELECT * FROM Owners
    """

    cursor.execute(query)

    records = cursor.fetchall()

    columns = [
        "Owner ID",
        "Full Name",
        "Email",
        "Phone"
    ]

    display_results(
        "Owners",
        records,
        columns
    )

    conn.close()


# =====================================================
# ADD OWNER
# =====================================================
def add_owner():

    owner_id = owner_id_entry.get()
    full_name = full_name_entry.get()
    email = email_entry.get()
    phone = phone_entry.get()

    if not all([owner_id, full_name, email, phone]):

        messagebox.showwarning(
            "Input Error",
            "Please fill all fields"
        )

        return

    conn = connect_to_db()

    if not conn:
        return

    cursor = conn.cursor()

    try:

        # Check Owner ID
        cursor.execute(
            "SELECT * FROM Owners WHERE owner_id = %s",
            (owner_id,)
        )

        if cursor.fetchone():

            messagebox.showerror(
                "Error",
                "Owner ID already exists"
            )

            conn.close()
            return

        # Check Email
        cursor.execute(
            "SELECT * FROM Owners WHERE email = %s",
            (email,)
        )

        if cursor.fetchone():

            messagebox.showerror(
                "Error",
                "Email already exists"
            )

            conn.close()
            return

        # Check Phone
        cursor.execute(
            "SELECT * FROM Owners WHERE phone = %s",
            (phone,)
        )

        if cursor.fetchone():

            messagebox.showerror(
                "Error",
                "Phone already exists"
            )

            conn.close()
            return

        query = """
        INSERT INTO Owners
        VALUES (%s, %s, %s, %s)
        """

        cursor.execute(
            query,
            (
                owner_id,
                full_name,
                email,
                phone
            )
        )

        conn.commit()

        messagebox.showinfo(
            "Success",
            "Owner Added Successfully"
        )

        show_owners()

    except Exception as e:

        messagebox.showerror(
            "Error",
            str(e)
        )

    finally:

        conn.close()


# =====================================================
# UPDATE OWNER
# =====================================================
def update_owner():

    owner_id = owner_id_entry.get()
    new_name = full_name_entry.get()
    new_email = email_entry.get()
    new_phone = phone_entry.get()

    if owner_id == "" or new_name == "" or new_email == "" or new_phone == "":

        messagebox.showwarning(
            "Input Error",
            "Please fill all fields"
        )

        return

    conn = connect_to_db()

    if not conn:
        return

    cursor = conn.cursor()

    try:

        # Check Email
        cursor.execute(
            """
            SELECT * FROM Owners
            WHERE email = %s
            AND owner_id != %s
            """,
            (new_email, owner_id)
        )

        if cursor.fetchone():

            messagebox.showerror(
                "Error",
                "Email already exists"
            )

            conn.close()
            return

        # Check Phone
        cursor.execute(
            """
            SELECT * FROM Owners
            WHERE phone = %s
            AND owner_id != %s
            """,
            (new_phone, owner_id)
        )

        if cursor.fetchone():

            messagebox.showerror(
                "Error",
                "Phone already exists"
            )

            conn.close()
            return

        query = """
        UPDATE Owners
        SET full_name = %s,
            email = %s,
            phone = %s
        WHERE owner_id = %s
        """

        cursor.execute(
            query,
            (
                new_name,
                new_email,
                new_phone,
                owner_id
            )
        )

        conn.commit()

        if cursor.rowcount > 0:

            messagebox.showinfo(
                "Success",
                "Owner Updated Successfully"
            )

        else:

            messagebox.showwarning(
                "Warning",
                "Owner Not Found"
            )

        show_owners()

    except Exception as e:

        messagebox.showerror(
            "Error",
            str(e)
        )

    finally:

        conn.close()


# =====================================================
# DELETE OWNER
# =====================================================
def delete_owner():

    owner_id = owner_id_entry.get()

    if owner_id == "":

        messagebox.showwarning(
            "Input Error",
            "Enter Owner ID"
        )

        return

    confirm = messagebox.askyesno(
        "Confirm",
        "Are you sure?"
    )

    if not confirm:
        return

    conn = connect_to_db()

    cursor = conn.cursor()

    try:

        cursor.execute(
            "DELETE FROM Licenses WHERE owner_id = %s",
            (owner_id,)
        )

        cursor.execute(
            "DELETE FROM Registrations WHERE owner_id = %s",
            (owner_id,)
        )

        cursor.execute(
            "DELETE FROM OwnershipTransfers WHERE new_owner_id = %s",
            (owner_id,)
        )

        cursor.execute(
            "DELETE FROM Owners WHERE owner_id = %s",
            (owner_id,)
        )

        conn.commit()

        if cursor.rowcount > 0:

            messagebox.showinfo(
                "Success",
                "Owner Deleted Successfully"
            )

        else:

            messagebox.showwarning(
                "Warning",
                "Owner Not Found"
            )

        show_owners()

    except Exception as e:

        messagebox.showerror(
            "Delete Error",
            str(e)
        )

    finally:

        conn.close()


# =====================================================
# EXPIRING REGISTRATIONS
# =====================================================
def expiring_registrations():

    conn = connect_to_db()

    cursor = conn.cursor()

    query = """
    SELECT DISTINCT
        o.full_name,
        v.plate_number,
        r.expiry_date

    FROM Owners o

    JOIN Registrations r
    ON o.owner_id = r.owner_id

    JOIN Vehicles v
    ON v.vehicle_id = r.vehicle_id

    WHERE r.expiry_date
    BETWEEN CURRENT_DATE
    AND CURRENT_DATE + INTERVAL 30 DAY
    """

    cursor.execute(query)

    records = cursor.fetchall()

    columns = [
        "Owner",
        "Plate Number",
        "Expiry Date"
    ]

    display_results(
        "Expiring Registrations",
        records,
        columns
    )

    conn.close()


# =====================================================
# STATISTICS DASHBOARD
# =====================================================
def statistics_dashboard():

    conn = connect_to_db()

    cursor = conn.cursor()

    stats = []

    queries = [

        ("Total Vehicles",
         "SELECT COUNT(*) FROM Vehicles"),

        ("Total Owners",
         "SELECT COUNT(*) FROM Owners"),

        ("Active Registrations",
         "SELECT COUNT(*) FROM Registrations WHERE status='Active'"),

        ("Expired Registrations",
         "SELECT COUNT(*) FROM Registrations WHERE status='Expired'")
    ]

    for title, query in queries:

        cursor.execute(query)

        result = cursor.fetchone()[0]

        stats.append((title, result))

    display_results(
        "Dashboard Statistics",
        stats,
        ["Statistic", "Value"]
    )

    conn.close()


# =====================================================
# REGISTRATION LABELS
# =====================================================
def registration_labels():

    conn = connect_to_db()

    cursor = conn.cursor()

    query = """
    SELECT
        registration_id,
        vehicle_id,
        expiry_date,

        CASE

            WHEN expiry_date < CURRENT_DATE
            THEN 'Expired'

            WHEN expiry_date BETWEEN CURRENT_DATE
            AND CURRENT_DATE + INTERVAL 30 DAY
            THEN 'Expiring Soon'

            ELSE 'Valid'

        END AS registration_label

    FROM Registrations
    """

    cursor.execute(query)

    records = cursor.fetchall()

    columns = [
        "Registration ID",
        "Vehicle ID",
        "Expiry Date",
        "Status Label"
    ]

    display_results(
        "Registration Labels",
        records,
        columns
    )

    conn.close()


# =====================================================
# CAIRO VEHICLES
# =====================================================
def cairo_vehicles():

    conn = connect_to_db()

    cursor = conn.cursor()

    query = """
    SELECT
        v.plate_number,
        v.make,
        v.model,
        o.full_name,
        o.email,
        o.phone

    FROM Vehicles v

    JOIN Registrations r
    ON v.vehicle_id = r.vehicle_id

    JOIN Owners o
    ON r.owner_id = o.owner_id

    WHERE r.region = 'Cairo'
    """

    cursor.execute(query)

    records = cursor.fetchall()

    columns = [
        "Plate",
        "Brand",
        "Model",
        "Owner",
        "Email",
        "Phone"
    ]

    display_results(
        "Cairo Vehicles",
        records,
        columns
    )

    conn.close()


# =====================================================
# MAIN APP
# =====================================================
app = ctk.CTk()

app.title("Vehicle Management System")

app.geometry("1200x750")


# =====================================================
# TITLE
# =====================================================
title_label = ctk.CTkLabel(
    app,
    text="🚗 Vehicle Management System 🚗",
    font=("Arial", 30, "bold")
)

title_label.pack(pady=20)


# =====================================================
# INPUT FRAME
# =====================================================
input_frame = ctk.CTkFrame(app)

input_frame.pack(pady=10)

owner_id_entry = ctk.CTkEntry(
    input_frame,
    placeholder_text="Owner ID",
    width=140
)

owner_id_entry.grid(
    row=0,
    column=0,
    padx=10,
    pady=10
)

full_name_entry = ctk.CTkEntry(
    input_frame,
    placeholder_text="Full Name",
    width=180
)

full_name_entry.grid(
    row=0,
    column=1,
    padx=10
)

email_entry = ctk.CTkEntry(
    input_frame,
    placeholder_text="Email",
    width=180
)

email_entry.grid(
    row=0,
    column=2,
    padx=10
)

phone_entry = ctk.CTkEntry(
    input_frame,
    placeholder_text="Phone",
    width=180
)

phone_entry.grid(
    row=0,
    column=3,
    padx=10
)


# =====================================================
# BUTTONS FRAME
# =====================================================
buttons_frame = ctk.CTkScrollableFrame(
    app,
    width=1150,
    height=180
)

buttons_frame.pack(pady=10)

buttons = [

    ("Add Owner", add_owner),
    ("Update Owner", update_owner),
    ("Delete Owner", delete_owner),
    ("Show Vehicles", show_vehicles),
    ("Show Owners", show_owners),
    ("Expiring Registrations", expiring_registrations),
    ("Statistics Dashboard", statistics_dashboard),
    ("Registration Labels", registration_labels),
    ("Cairo Vehicles", cairo_vehicles)
]

row = 0
col = 0

for text, command in buttons:

    btn = ctk.CTkButton(
        buttons_frame,
        text=text,
        command=command,
        width=220,
        height=40,
        font=("Arial", 15, "bold")
    )

    btn.grid(
        row=row,
        column=col,
        padx=10,
        pady=10
    )

    col += 1

    if col == 3:

        col = 0
        row += 1


# =====================================================
# RESULT TEXTBOX
# =====================================================
result_textbox = ctk.CTkTextbox(
    app,
    width=1100,
    height=350,
    font=("Consolas", 15)
)

result_textbox.pack(pady=20)

result_textbox.insert(
    "end",
    "Welcome to Vehicle Management System"
)

result_textbox.configure(state="disabled")


# =====================================================
# RUN APP
# =====================================================
app.mainloop()