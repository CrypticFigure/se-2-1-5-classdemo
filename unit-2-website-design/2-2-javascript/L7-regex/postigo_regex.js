/*
    Program Name:   positgo_regex.js
    Coded By:       Sebastian Postigo
    Date Submitted: 12/9/26
    Description:    Validate contact info with regex
*/

// Define initial test variables for first name, last name, and email
let firstName = "Sebastian";
let lastName = "Postigo";
let email = "sepostigo@ctemc.org";

// Checks if paramters follow required regular expressions
function validation(firstName, lastName, email) {
    // Only contains letters (capital or lowercase)
    // from start to end
    let firstNameRegex = /^[a-zA-Z]+$/;
    let lastNameRegex = /^[a-zA-Z]+$/;

    // Begins with any amount of letters or numbers
    // After the @ symbol, can have 'ctemc', 'gmail', or 'yahoo'
    // After . (escape character '\' to look for . in particular),
    // checks for 'org', 'com', or 'edu'
    let emailRegex = /[a-zA-Z0-9]+@(ctemc|gmail|yahoo)\.(org|com|edu)$/;

    // Checks if any input is empty or only has spaces
    if (isEmptyorSpaces(firstName) || isEmptyorSpaces(lastName) || isEmptyorSpaces(email)) {
        console.log("Please complete all fields.");
        return false; // Returns false and doesn't run the rest of the function
    }

    // Checks all parameters for if they don't match the regex
    // and if so, log error and return false
    if (!firstNameRegex.test(firstName)) {
        console.log("The first name should only contain letters.");
        return false;
    }
    if (!lastNameRegex.test(lastName)) {
        console.log("The last name should only contain letters.");
        return false;
    }
    if (!emailRegex.test(email)) {
        console.log("The email does not follow the required format.");
        return false;
    }

    // Everything follows the corresponding regex, log success and return true
    console.log("All inputs have been validated!");
    return true;
}

// Checks if the paramter string is empty or only has spaces
function isEmptyorSpaces(str) {
    // First checks if null
    // Then checks if it is only any amount of spaces (beginning to end), or no spaces
    return str === null || str.match(/^ *$/) !== null;
}

validation(firstName, lastName, email); // validates initial parameters
validation("Sebastian1", "Postigo", "sepostigo@ctemc.org"); // validates with a num in firstname
validation("Sebastian", "Postigo1", "sepostigo@ctemc.org"); // validates with a num in lastname
validation("Sebastian", "Postigo", "sepostigo*@ctemc.org"); // validates with a special character in the handle
validation("Sebastian", "Postigo", "sepostigo@hotmail.net"); // validates with invalid domain & extension