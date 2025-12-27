# mfp-db-to-excel

This is a tool for a very specific purpose.
Some time ago, a user posted an complex [Excel sheet on the MyFitnessPal forum](https://community.myfitnesspal.com/en/discussion/1122752/export-and-analyze-your-own-data-in-excel) for analyzing their MFP data.
Unfortunately, it pulls in the data via Internet Explorer which does not work for me anymore.
As an alternative, this pulls in the data from a copy of the sqlite database the MFP app creates on Android.
This get this database, you need root.
[Adb might work as well](https://stackoverflow.com/questions/13006315/how-to-access-data-data-folder-in-android-device), but I have not tested it.

This tool takes the path to the db and the excel sheet, reads the data from the db and writes it to the excel sheet.

## Installation

This tool is managed with [uv](https://docs.astral.sh/uv/).
First, [install uv](https://docs.astral.sh/uv/getting-started/installation/).
Afterwards, you can run this tool with
````bash
uv run mfp-db-to-excel <db> <excel>
````
in your local clone of the repository.
