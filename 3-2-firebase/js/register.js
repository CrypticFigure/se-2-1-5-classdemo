// This JS file is for registering a new app user ---------------------------//

// ----------------- Firebase Setup & Initialization ------------------------//
// Import the functions you need from the SDKs you need
  import { initializeApp } from "https://www.gstatic.com/firebasejs/13.5.1/firebase-app.js";

  import { getAuth, createUserWithEmailAndPassword } 
    from "https://www.gstatic.com/firebasejs/13.5.1/firebase-auth.js";

  import { getDatabase, ref, set } 
    from "https://www.gstatic.com/firebasejs/13.5.1/firebase-database.js";

  // Your web app's Firebase configuration
  const firebaseConfig = {
    apiKey: "AIzaSyD6_UcLltde47d-utPzFxIUecdLEWkhjFA",
    authDomain: "se-321-firebase-demo-f386d.firebaseapp.com",
    databaseURL: "https://se-321-firebase-demo-f386d-default-rtdb.firebaseio.com",
    projectId: "se-321-firebase-demo-f386d",
    storageBucket: "se-321-firebase-demo-f386d.firebasestorage.app",
    messagingSenderId: "380949216065",
    appId: "1:380949216065:web:2acb5944c2d97370677fc0"
  };

  // Initialize Firebase
  const app = initializeApp(firebaseConfig);

  // Initialize Firebase Authentication
  const auth = getAuth();

  // Returns instance of database
  const db = getDatabase(app);



// ---------------- Register New Uswer --------------------------------//
document.getElementById('submitData').onclick = function() {
  const firstName = document.getElementById('firstName').value;
  const lastName = document.getElementById('lastName').value;
  const email = document.getElementById('userEmail').value;

  // Firebase requires a password of at least 6 characters
  const password = document.getElementById('userPass').value;

  // Validate the user inputs
  if (!validation(firstName, lastName, email, password)) {
    return;
  };

  // Create new app user using email/password auth
  createUserWithEmailAndPassword(auth, email, password)
  .then((userCredential) => {
    // User account created successfully
    const user = userCredential.user;
    
    // Add user account information to the realtime database
    // "Set" creates a new reference or completely replace an existing
    // Each new user will be placed under the 'users' node
    set(ref(db, 'users/' + user.uid + '/accountInfo'), {
      uid: user.uid,     // Save user UID for home.js script
      email: email,
      firstname: firstName,
      lastname: lastName
    })
    .then(() => {
      // Data saved successfully
      alert('User created successfully!');
      // window.location="signIn.html"      // Redirect the browser to the Sign In page after account creation
    })
    .catch((error) => {
      // The data was not saved successfully
      alert(error);
    }).catch((error) => {
      const errorCode = error.code;
      const errorMessage = error.message;
      alert(errorMessage);
    });
  });


}



// --------------- Check for null, empty ("") or all spaces only ------------//
function isEmptyorSpaces(str){
  return str === null || str.match(/^ *$/) !== null
}

// ---------------------- Validate Registration Data -----------------------//
function validation(firstName, lastName, email, password) {
  let fNameRegex = /^[a-zA-Z]+$/;
  let lNameRegex = /^[a-zA-Z]+$/;
  let emailRegex = /^[a-zA-Z0-9]+@ctemc\.org$/;

  if (isEmptyorSpaces(firstName) || isEmptyorSpaces(lastName) ||
        isEmptyorSpaces(email) || isEmptyorSpaces(password)) {
          alert("Please complete all fields");
          return false;
        }
  
  if (!fNameRegex.test(firstName)) {
    alert("The first name should only contain letters.");
    return false;
  }

  if (!lNameRegex.test(lastName)) {
    alert("The last name should only contain letters.");
    return false;
  }
  
  if (!emailRegex.test(email)) {
    alert("The email should contain only letters or numbers, followed by @ctemc.org");
    return false;
  }

  return true;
}


