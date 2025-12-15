def process_workbook(filename):
    """
    This function does ALL the work!
    Just give it a filename and it handles everything.
    """
    # Load the file
    workbook = xl.load_workbook()
    sheet = workbook['Sheet1']

    # Update prices
    for row in range(2, sheet.max_row + 1):
        cell = sheet.cell(row, 3)
        sheet.cell(row, 4).value = cell.value * 0.9

    # Add chart


    # Save
    new_filename = filename.replace('.xlsx', '_updated.xlsx')
    workbook.save(new_filename)
    print(f"✅ Processed {filename} → {new_filename}")


# Now you can use it over and over!
