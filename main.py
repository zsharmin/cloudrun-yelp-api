from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

YELP_API_KEY = "4GeLb3XrWYSp3KnoXVc-mx8-5-ZKzW9FmNDrW-HzcBatARfPsOzLuxBVFlqVWNlXDIhbgXu1XhyYjGHAM8FqQ5b4PyFZzB61XSJ6-xFbCsMUfS8Fq84bgfdpQioZaHYx"


@app.route('/hot')
def hot():
    zipcode = request.args.get('zipcode')
    output_format = request.args.get('format', 'json').lower()

    if not zipcode:
        return "Missing zipcode", 400
    
    headers = {
        "Authorization": f"Bearer {YELP_API_KEY}"
    }
    params = {
        "location": zipcode,
        "radius": 5000,
        "attributes": "hot_and_new",
        "limit": 10
    }

    response = requests.get("https://api.yelp.com/v3/businesses/search", headers=headers, params=params)
    data = response.json()

    businesses = []
    for biz in data.get('businesses', []):
        distance_miles = round(biz.get('distance', 0) * 0.000621371, 1)
        categories = [cat['title'] for cat in biz.get('categories', [])]

        businesses.append({
            "name": biz.get("name"),
            "url": biz.get("url"),
            "categories": categories,
            "location": biz.get("location", {}).get("display_address", []),
            "phone": biz.get("display_phone"),
            "distance": f"{distance_miles} miles"
        })

    if output_format == 'html':
        html = "<h2>Hot and New Businesses</h2><ul>"
        for biz in businesses:
            html += f"<li><b>{biz['name']}</b><br>"
            html += f"Categories: {', '.join(biz['categories'])}<br>"
            html += f"Location: {', '.join(biz['location'])}<br>"
            html += f"Phone: {biz['phone']}<br>"
            html += f"Distance: {biz['distance']}<br>"
            html += f"<a href='{biz['url']}'>View on Yelp</a></li><br><br>"
        html += "</ul>"
        return html
        
    return jsonify(businesses)

if __name__ == '__main__':
    import os
    port = int(os.environ.get("PORT", 8080))
    app.run(host='0.0.0.0', port=port)