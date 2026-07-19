import React, { useState, useEffect } from 'react';
import marked from 'marked';
import api from '../services/api';

const TaskBoard = () => {
  const [tasks, setTasks] = useState([]);

  useEffect(() => {
    // Fetch tasks using vulnerable axios
    api.get('/tasks')
      .then(response => {
        setTasks(response.data);
      })
      .catch(error => console.error("Failed to fetch tasks", error));
  }, []);

  return (
    <div className="task-board">
      <h2>Your Tasks</h2>
      <ul>
        {tasks.map(task => (
          <li key={task.id}>
            {/* marked 0.3.5 is heavily vulnerable to XSS */}
            <div dangerouslySetInnerHTML={{ __html: marked(task.title) }} />
            <span className="status">[{task.status}]</span>
          </li>
        ))}
      </ul>
    </div>
  );
};

export default TaskBoard;
