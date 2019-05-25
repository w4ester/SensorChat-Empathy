## story: report broken sidewalk with frustration
* greet
  - utter_greet
* report_broken_sidewalk
  - action_start_empathy
* express_frustration
  - action_validate_emotion
* provide_location
  - utter_report_logged

## story: report blocked ramp angry
* report_blocked_ramp
  - action_start_empathy
* express_anger
  - action_validate_emotion
  - utter_ask_location
* provide_location
  - utter_report_logged
