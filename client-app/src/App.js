import React from 'react';
import './App.css';
import PatientList from './components/PatientList';

function App() {
  return (
    <div className="App">
      <header className="App-header">
        <h1>Hospital Management System</h1>
      </header>
      <main>
        <PatientList />
      </main>
    </div>
  );
}

export default App;
