from datetime import datetime



def convert_iso_to_desired_format():
    # 1. Define the ISO 8601 datetime string (Example: UTC time)
    iso_datetime_string = "2025-12-02T15:24:06.000000+00:00"

    # --- Conversion Steps ---

    # 2. Parse the ISO string into a datetime object
    # datetime.fromisoformat() handles most standard ISO 8601 formats, 
    # including those with timezone information (like +00:00).
    try:
        dt_object = datetime.fromisoformat(iso_datetime_string)
        
        # 3. Format the datetime object into the desired string format
        # %m: Month as a zero-padded decimal number.
        # %d: Day of the month as a zero-padded decimal number.
        # %Y: Year with century as a decimal number.
        # %H: Hour (24-hour clock) as a zero-padded decimal number.
        # %M: Minute as a zero-padded decimal number.
        # %S: Second as a zero-padded decimal number.
        formatted_date_string = dt_object.strftime("%m/%d/%Y %H:%M:%S")

        print(f"ISO Input:        {iso_datetime_string}")
        print(f"Datetime Object:  {dt_object}")
        print(f"Desired Output:   {formatted_date_string}")
        
    except ValueError as e:
        print(f"Error: The input string is not a valid ISO 8601 format. {e}")
        

def convert_to_format(format_string: str) -> str:
    # 1. Define the ISO 8601 datetime string (Example: UTC time)
    iso_datetime_string = "2025-12-02T15:24:06.000000+00:00"

    # --- Conversion Steps ---

    # 2. Parse the ISO string into a datetime object
    # datetime.fromisoformat() handles most standard ISO 8601 formats, 
    # including those with timezone information (like +00:00).
    try:
        dt_object = datetime.fromisoformat(iso_datetime_string)
        
        # 3. Format the datetime object into the desired string format
        formatted_date_string = dt_object.strftime(format_string)

        print(f"ISO Input:        {iso_datetime_string}")
        print(f"Datetime Object:  {dt_object}")
        print(f"Desired Output:   {formatted_date_string}")
        
    except ValueError as e:
        print(f"Error: The input string is not a valid ISO 8601 format. {e}")
        
        
def convert_now_to_format(format_string: str) -> str:
    try:
        # 1. Get the current datetime
        dt_object = datetime.now()
        
        # 2. Format the datetime object into the desired string format
        formatted_date_string = dt_object.strftime(format_string)
        
        print(f"Current Datetime: {dt_object}")
        print(f"Desired Output:   {formatted_date_string}")
        return formatted_date_string
        
    except ValueError as e:
        print(f"Error: The input string is not a valid ISO 8601 format. {e}")
        
        

# execute 
#convert_iso_to_desired_format()


#convert_to_format("%m/%d/%Y %H:%M:%S")


convert_now_to_format("%m/%d/%Y %H:%M:%S")
convert_now_to_format("%m/%d/%YT%H:%M:%S")