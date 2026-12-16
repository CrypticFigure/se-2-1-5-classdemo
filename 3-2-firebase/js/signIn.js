// ----------------- User Sign-In Page --------------------------------------//

// ----------------- Firebase Setup & Initialization ------------------------//
// Import the functions you need from the SDKs you need
  import { initializeApp } from "https://www.gstatic.com/firebasejs/13.5.1/firebase-app.js";

  import { getAuth, signInWithEmailAndPassword } 
    from "https://www.gstatic.com/firebasejs/13.5.1/firebase-auth.js";

  import { getDatabase, ref, update, get } 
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


// ---------------------- Sign-In User ---------------------------------------//
document.getElementById('signIn').onclick = function() {
    
    // Get user's email and password for sign in
    const email = document.getElementById('loginEmail').value;
    const password = document.getElementById('loginPassword').value;
    console.log(email, password);

    // Attempt to sign user in
    signInWithEmailAndPassword(auth, email, password)
    .then((userCredential) => {
        // Store the user credential and the user ID
        const user = userCredential.user;

        // Log sign-in date in the database
        // Update will only add the last login info and won't overwrite anything else
        let logDate = new Date();
        update(ref(db, 'users/' + user.uid + '/accountInfo'), {
            last_login: logDate
        })
        .then(() => {
            alert('User signed in successfully!');

            // Get snapshot of all the user information (including uid) that will be passed
            // to the login() function and stored in session or local
            // snapshot - copy of a system's state at a specific point in time
            get(ref(db, 'users/' + user.uid + '/accountInfo')).then((snapshot) => {
                if (snapshot.exists()) {
                    console.log(snapshot.val());
                    logIn(snapshot.val());
                } else {
                    console.log("User does not exist.");
                }
            })
            .catch((error) => {
                console.log(error);
            });
        })
        .catch((error) => {
            // Sign-in failed
            alert(error);
        });
    })
    .catch((error) => {
        const errorMessage = error.message;
        alert(errorMessage);
    });
}




// ---------------- Keep User Logged In ----------------------------------//
function logIn(user) {
    let keepLoggedIn = document.getElementById('keepLoggedInSwitch').ariaChecked;

    // Session storage is temporary (only while the session is active)
    // Information saved as a string (must convert JS object to a string)
    // Session storage will be cleared with a signOut() function in home.js

    if (!keepLoggedIn) {
        sessionStorage.setItem('user', JSON.stringify(user));
        console.log(JSON.stringify(user));
        window.location = "home.html";      // Redirect to home.html
    }
    
    // Local storage is permanent (unless clear browsing data) and will keep you logged in
    // Local storage will be cleared with a signOut() function in home.js
    else {
        localStorage.setItem('keepLoggedIn', 'yes');
        localStorage.setItem('user', JSON.stringify(user));
        console.log('user', JSON.stringify(user));
        window.location = "home.html";
    }
}