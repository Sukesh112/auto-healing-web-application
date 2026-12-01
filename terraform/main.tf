
resource "aws_security_group" "auto_healing_sg" {
  name        = "auto-healing-security-group"
  description = "Security group for Auto Healing Application"

  ingress {
    description = "SSH access"
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["49.156.106.20/32"]
  }

  ingress {
    description = "Flask application"
    from_port   = 5000
    to_port     = 5000
    protocol    = "tcp"
    cidr_blocks = ["49.156.106.20/32"]
  }

  ingress {
    description = "Monitoring dashboard"
    from_port   = 5001
    to_port     = 5001
    protocol    = "tcp"
    cidr_blocks = ["49.156.106.20/32"]
  }

  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }

  tags = {
    Name = "Auto-Healing-Security-Group"
  }
}

resource "aws_instance" "auto_healing_server" {
  ami                    = "ami-0f918f7e67a3323f0"
  instance_type          = var.instance_type
  key_name               = "auto-healing-key"
  vpc_security_group_ids = [aws_security_group.auto_healing_sg.id]

  tags = {
    Name        = "Auto-Healing-Server"
    Project     = "Auto-Healing-App"
    Environment = "Development"
  }
}
