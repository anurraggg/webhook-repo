function formatDate(isoString) {
    const date = new Date(isoString);
    
    // Format: 1st April 2021 - 9:30 PM UTC
    const day = date.getUTCDate();
    const month = date.toLocaleString('en-US', { month: 'long', timeZone: 'UTC' });
    const year = date.getUTCFullYear();
    
    let hours = date.getUTCHours();
    const minutes = date.getUTCMinutes().toString().padStart(2, '0');
    const ampm = hours >= 12 ? 'PM' : 'AM';
    hours = hours % 12;
    hours = hours ? hours : 12; // the hour '0' should be '12'
    
    // Suffix for day
    const suffix = (day) => {
        if (day > 3 && day < 21) return 'th';
        switch (day % 10) {
            case 1:  return "st";
            case 2:  return "nd";
            case 3:  return "rd";
            default: return "th";
        }
    };

    return `${day}${suffix(day)} ${month} ${year} - ${hours}:${minutes} ${ampm} UTC`;
}

function createEventCard(event) {
    const div = document.createElement('div');
    div.className = `event-card ${event.action}`;
    
    let content = '';
    const timestamp = formatDate(event.timestamp);

    if (event.action === 'PUSH') {
        content = `<span class="highlight">"${event.author}"</span> pushed to <span class="highlight">"${event.to_branch}"</span>`;
    } else if (event.action === 'PULL_REQUEST') {
        content = `<span class="highlight">"${event.author}"</span> submitted a pull request from <span class="highlight">"${event.from_branch}"</span> to <span class="highlight">"${event.to_branch}"</span>`;
    } else if (event.action === 'MERGE') {
        content = `<span class="highlight">"${event.author}"</span> merged branch <span class="highlight">"${event.from_branch}"</span> to <span class="highlight">"${event.to_branch}"</span>`;
    }

    div.innerHTML = `
        <div class="event-content">${content}</div>
        <span class="timestamp">on ${timestamp}</span>
    `;
    
    return div;
}

async function fetchEvents() {
    try {
        const response = await fetch('/api/events');
        const events = await response.json();
        
        const container = document.getElementById('events-container');
        
        if (events.length === 0) {
            container.innerHTML = '<div class="loading">No events found yet...</div>';
            return;
        }

        // Clear current content (simple approach, could be optimized to only append new ones)
        container.innerHTML = '';
        
        events.forEach(event => {
            container.appendChild(createEventCard(event));
        });
    } catch (error) {
        console.error('Error fetching events:', error);
    }
}

// Poll every 15 seconds
setInterval(fetchEvents, 15000);

// Initial fetch
fetchEvents();
