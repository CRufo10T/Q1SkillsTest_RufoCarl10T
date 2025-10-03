from pyscript import  document



# Order Form
def orderform(e): 
    order_summary = document.getElementById("order-summary") 
    order_summary.innerHTML = ""   # Clear any previous content in the order summary

    # Get customer details from the input fields
    name = document.getElementById("name").value.strip()
    address = document.getElementById("address").value.strip()
    phone_number = document.getElementById("phone-number").value.strip()

    # Check if any required customer details are missing
    if not name or not address or not phone_number:
        order_summary.innerHTML = "Please fill in the name, address, and phone number before placing your order."
        return   
    
    # Get all checkboxes inside the form
    checkboxes = document.querySelectorAll("form input[type='checkbox']")
    subtotal = 0.0   # Variable to store the total price
    selected = False

    # Loop through each checkbox
    for checkbox in checkboxes:
        if checkbox.checked: 
            price = float(checkbox.getAttribute("data-price"))   # Get the price from the checkbox attribute
            subtotal += price   # Add the price to the subtotal
            selected = True

    # ✅ Moved outside of the loop
    if not selected:
        order_summary.innerHTML = "Please select at least one item."
        return

    # Create the order summary message
    summary_message = f"""Order for:  {name}
    Address:  {address}
    Number:   {phone_number}
    Subtotal: ₱{subtotal}
    """
    order_summary.innerText = summary_message