# SImpleWEBSever
# EX01 Developing a Simple Webserver
## Date:

## AIM:
To develop a simple webserver to serve html pages and display the Device Specifications of your Laptop.

## DESIGN STEPS:
### Step 1: 
HTML content creation.

### Step 2:
Design of webserver workflow.

### Step 3:
Implementation using Python code.

### Step 4:
Import the necessary modules.

### Step 5:
Define a custom request handler.

### Step 6:
Start an HTTP server on a specific port.

### Step 7:
Run the Python script to serve web pages.

### Step 8:
Serve the HTML pages.

### Step 9:
Start the server script and check for errors.

### Step 10:
Open a browser and navigate to http://127.0.0.1:8000 (or the assigned port).

## PROGRAM:
### <!DOCTYPE html>
### <html>
### <head><title>Simple Web Server</title>
### <style>
### body{ font-family:Arial; text-align:center; background:#e0f2ff; padding:50px; }
### box{ background:white; padding:30px; border-radius:15px; display:inline-block; }
### h1{ color:#0066cc; }
### </style>
### </head>
### <body>
### <div class="box">
### <h1>Hello! My Simple Web Server is Working</h1>
### <p>This page is served using Python HTTP Server</p>
### <p><b>Name: Tharika p</b></p>
### <p>Ex: Simple Web Server</p>
### </div>
### </body>
### </html>

 ###server.py
 ###from http.server import SimpleHTTPRequestHandler, HTTPServer

### class MyHandler(SimpleHTTPRequestHandler):
###    def do_GET(self):
###       if self.path == '/':
###           self.path = '/index.html'
###        return super().do_GET()

### PORT = 8000
### server = HTTPServer(('localhost', PORT), MyHandler)
### print("Server running at http://localhost:8000")
### server.serve_forever()

## OUTPUT:
<img width="983" height="507" alt="image" src="https://github.com/user-attachments/assets/5a272a31-b7d8-4479-928e-3d92bb518889" />


## RESULT:
The program for implementing simple webserver is executed successfully.
