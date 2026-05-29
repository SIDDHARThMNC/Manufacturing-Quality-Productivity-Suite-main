"""Model Context Protocol (MCP) implementation for agent communication."""
import json
from typing import Dict, Any, List


class MCPMessage:
    """MCP message format."""
    
    def __init__(self, agent_name: str, message_type: str, content: Dict[str, Any]):
        """
        Create MCP message.
        
        Args:
            agent_name: Sending agent name
            message_type: Type of message (request, response, notification)
            content: Message content
        """
        self.agent_name = agent_name
        self.message_type = message_type
        self.content = content
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            'agent': self.agent_name,
            'type': self.message_type,
            'content': self.content
        }
    
    def to_json(self) -> str:
        """Convert to JSON."""
        return json.dumps(self.to_dict())


class MCPBroker:
    """Message broker for inter-agent communication."""
    
    def __init__(self):
        """Initialize MCP broker."""
        self.message_queue: List[MCPMessage] = []
        self.subscribers: Dict[str, List[callable]] = {}
    
    def publish(self, message: MCPMessage):
        """
        Publish message.
        
        Args:
            message: MCP message
        """
        self.message_queue.append(message)
        
        # Notify subscribers
        agent = message.agent_name
        if agent in self.subscribers:
            for callback in self.subscribers[agent]:
                callback(message)
    
    def subscribe(self, agent_name: str, callback: callable):
        """
        Subscribe to agent messages.
        
        Args:
            agent_name: Agent to subscribe to
            callback: Callback function
        """
        if agent_name not in self.subscribers:
            self.subscribers[agent_name] = []
        self.subscribers[agent_name].append(callback)
    
    def get_messages(self, agent_name: str = None) -> List[MCPMessage]:
        """
        Get messages from queue.
        
        Args:
            agent_name: Filter by agent (optional)
        
        Returns:
            List of messages
        """
        if agent_name:
            return [m for m in self.message_queue if m.agent_name == agent_name]
        return self.message_queue
    
    def clear_queue(self):
        """Clear message queue."""
        self.message_queue = []


# Global MCP broker instance
mcp_broker = MCPBroker()
