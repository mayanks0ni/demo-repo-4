import React from 'react';
import TaskBoard from './components/TaskBoard';

function App() {
  return (
    <div className="App">
      <header className="App-header">
        <h1>TaskVault (Vulnerable Demo)</h1>
      </header>
      <main>
        <TaskBoard />
      </main>
    </div>
  );
}

export default App;
