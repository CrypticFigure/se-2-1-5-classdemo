/* JSON Demonstration Using COVID-19 Data
   Populate HTML by dynamically adding rows
 */

async function getData() {
  // Define variables to store data
  const state = [];
  const positive = [];
  const hospitalized = [];
  let avgCases;
  let avgHospitalized

  const tbodyEl = document.querySelector('tbody');  // Select <tbody> element
  // querySelector retrieves an element using any valid CSS selector (class, id, or tag)
  // This returns a node list which supports array methods such as forEach
  // Newer method compared to getElementById()
  // Grabs the first element that matches the criteria

  // getElementByID() is another option but it only selects by ID
  // getElementById() returns an HTML collection that will change as the DoM changes

  const data = await fetch("covid19.json") // fetch data
    .then(data => data.json())             // Convert response to JS object
    .then(data => {
      // console.log(data);

      let total_hospitalized = 0;
      let total_cases = 0;

      // Push data into the HTML table and add the rows one at a time
      for (let i = 0; i < data.length; i++) {
        state.push(data[i].state);
        positive.push(data[i].positive);
        hospitalized.push(data[i].hospitalizedCurrently)
        total_hospitalized += hospitalized[i];
        total_cases += positive[i];

        // Dynamically add table rows using string interpolation
        tbodyEl.innerHTML += `
        <tr>
          <td class="state">${state[i]}</td>
          <td class="positives">${positive[i]}</td>
        </tr>`;
      }

      avgCases = total_cases / data.length
      avgHospitalized = total_hospitalized / data.length
    })

    return {state, positive, hospitalized, avgCases, avgHospitalized}
}

getData();