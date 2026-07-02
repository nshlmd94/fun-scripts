import xml.etree.ElementTree as ET
import json
from datetime import datetime
from flask import Flask, jsonify, render_template, redirect

# create a flask server for this file
app = Flask(__name__)

try:
    tree = ET.parse('export.xml')
    root = tree.getroot()
except FileNotFoundError:
    root = None

# flask routes
@app.route("/", methods=['GET'])
def index():
    return render_template("index.html")


@app.route("/api/summary", methods=['GET'])
def summaryData():
    if root is None:
        return jsonify({'error': 'Data file not found'}), 500
    bodyMass = bodyMassRecords()
    workout = workoutRecords()
    summary = {"weight": bodyMass, "workout": workout}
    return jsonify(summary)
        

@app.route("/api/weight", methods=['GET'])
def weight():
    if root is None:
        return jsonify({'error': 'Data file not found'}), 500
    bodyMass = bodyMassRecords()
    return jsonify(bodyMass)

@app.route("/api/workout", methods=['GET'])
def workout():
    if root is None:
        return jsonify({'error': 'Data file not found'}), 500
    weight = workoutRecords()
    return jsonify(weight)

@app.errorhandler(404)
def not_found(e):
    return jsonify({'error': 'Route not found'}), 404

"""
@app.route("api/foodintake", methods=['GET', 'POST'])
def calories():
    ...
"""

# parse data from XML files
def bodyMassRecords():
    bodyMassData = []
    # iterate over all elements
    for element in root:
        if element.tag == 'Record' and element.attrib['type'] == 'HKQuantityTypeIdentifierBodyMass':
            bodyMassData.append({'date': element.attrib.get('creationDate', 'unknown'), 
                                 'value': element.attrib.get('value', 'unknown')})
    return bodyMassData
       
def workoutRecords():
    workoutData = []
    cutoffDate = datetime.strptime('2026-04-01', '%Y-%m-%d')
    for element in root:
        if element.tag == "Workout" and element.attrib['workoutActivityType'] == 'HKWorkoutActivityTypeTraditionalStrengthTraining':
            stats = element.findall('WorkoutStatistics')
            for stat in stats:
                if stat.attrib.get('startDate') is None:
                    continue
                workoutDate = datetime.strptime(stat.attrib['startDate'][:10], '%Y-%m-%d')
                dateStr = stat.attrib['startDate'][:10]    
                if workoutDate > cutoffDate and stat.attrib['type'] == 'HKQuantityTypeIdentifierActiveEnergyBurned': 
                    workoutData.append({'date': dateStr, 
                                        'calories burned': stat.attrib.get('sum', 'unknown')})
    return workoutData