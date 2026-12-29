import os
import csv
import glob
import logging

logger = logging.getLogger("generator")

def generate_results_html(stats_dir="stats", output_file="results.html"):
    """
    Generates an HTML file with a table of all matches found in the stats directory.
    """
    csv_files = glob.glob(os.path.join(stats_dir, "*.csv"))
    if not csv_files:
        logger.warning("No CSV files found in stats directory.")
        return

    all_data = []
    leagues = set()
    dates = set()
    teams = set()

    for file in csv_files:
        try:
            with open(file, mode='r', encoding='utf-8-sig') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    all_data.append(row)
                    leagues.add(row.get('league', ''))
                    dates.add(row.get('date', ''))
                    teams.add(row.get('home_team', ''))
                    teams.add(row.get('away_team', ''))
        except Exception as e:
            logger.error(f"Error reading {file}: {e}")

    # Clean up empty values
    leagues = sorted([l for l in leagues if l])
    dates = sorted([d for d in dates if d])
    teams = sorted([t for t in teams if t])

    # HTML Template
    html_template = """
<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <title>Результаты матчей</title>
    <style>
        body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; margin: 20px; background-color: #f4f7f6; }
        h1 { color: #333; text-align: center; }
        .filters { 
            background: #fff; 
            padding: 20px; 
            border-radius: 8px; 
            box-shadow: 0 2px 4px rgba(0,0,0,0.1); 
            margin-bottom: 20px; 
            display: flex; 
            gap: 20px; 
            justify-content: center; 
            flex-wrap: wrap;
        }
        .filter-group { display: flex; flex-direction: column; gap: 5px; }
        .filter-group label { font-weight: bold; font-size: 14px; }
        .filter-group select { padding: 8px; border-radius: 4px; border: 1px solid #ccc; min-width: 150px; }
        .container { background: #fff; padding: 20px; border-radius: 8px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); overflow-x: auto; }
        table { width: 100%; border-collapse: collapse; }
        th, td { padding: 12px; text-align: left; border-bottom: 1px solid #ddd; }
        th { background-color: #eee; cursor: pointer; }
        tr:hover { background-color: #f9f9f9; }
        .hidden { display: none; }
    </style>
</head>
<body>
    <h1>Результаты матчей</h1>
    
    <div class="filters">
        <div class="filter-group">
            <label for="filter-date">Дата:</label>
            <select id="filter-date" onchange="filterTable()">
                <option value="">Все даты</option>
                {date_options}
            </select>
        </div>
        <div class="filter-group">
            <label for="filter-league">Чемпионат:</label>
            <select id="filter-league" onchange="filterTable()">
                <option value="">Все чемпионаты</option>
                {league_options}
            </select>
        </div>
        <div class="filter-group">
            <label for="filter-team">Команда:</label>
            <select id="filter-team" onchange="filterTable()">
                <option value="">Все команды</option>
                {team_options}
            </select>
        </div>
    </div>

    <div class="container">
        <table id="results-table">
            <thead>
                <tr>
                    <th>Дата</th>
                    <th>Время</th>
                    <th>Чемпионат</th>
                    <th>Хозяева</th>
                    <th>Гости</th>
                    <th>Статус</th>
                    <th>Счет</th>
                    <th>Углы</th>
                    <th>ЖК</th>
                    <th>Источник</th>
                </tr>
            </thead>
            <tbody>
                {table_rows}
            </tbody>
        </table>
    </div>

    <script>
        function filterTable() {
            const dateVal = document.getElementById('filter-date').value;
            const leagueVal = document.getElementById('filter-league').value;
            const teamVal = document.getElementById('filter-team').value;
            const rows = document.querySelectorAll('#results-table tbody tr');

            rows.forEach(row => {
                const date = row.cells[0].textContent;
                const league = row.cells[2].textContent;
                const homeTeam = row.cells[3].textContent;
                const awayTeam = row.cells[4].textContent;

                const dateMatch = !dateVal || date === dateVal;
                const leagueMatch = !leagueVal || league === leagueVal;
                const teamMatch = !teamVal || (homeTeam === teamVal || awayTeam === teamVal);

                if (dateMatch && leagueMatch && teamMatch) {
                    row.classList.remove('hidden');
                } else {
                    row.classList.add('hidden');
                }
            });
        }

        document.querySelectorAll('th').forEach(th => th.addEventListener('click', () => {
            const table = th.closest('table');
            const tbody = table.querySelector('tbody');
            const rows = Array.from(tbody.querySelectorAll('tr'));
            const index = Array.from(th.parentNode.children).indexOf(th);
            const ascending = th.dataset.asc === 'true';

            rows.sort((a, b) => {
                const aVal = a.cells[index].textContent;
                const bVal = b.cells[index].textContent;
                return ascending ? aVal.localeCompare(bVal) : bVal.localeCompare(aVal);
            });

            th.dataset.asc = !ascending;
            rows.forEach(row => tbody.appendChild(row));
        }));
    </script>
</body>
</html>
"""
    
    # Prepare options
    date_options = "".join([f'<option value="{d}">{d}</option>' for d in dates])
    league_options = "".join([f'<option value="{l}">{l}</option>' for l in leagues])
    team_options = "".join([f'<option value="{t}">{t}</option>' for t in teams])
    
    # Prepare rows
    rows = []
    for row in all_data:
        # Formatting a few fields for better display
        score = f"{row.get('home_goals', '')} : {row.get('away_goals', '')}"
        corners = f"{row.get('home_corners', '0')} : {row.get('away_corners', '0')} ({row.get('total_corners', '')})"
        yellow = f"{row.get('home_yellow', '0')} : {row.get('away_yellow', '0')} ({row.get('total_yellow', '')})"
        
        rows.append(f"""
                <tr>
                    <td>{row.get('date', '')}</td>
                    <td>{row.get('kickoff_time', '')}</td>
                    <td>{row.get('league', '')}</td>
                    <td>{row.get('home_team', '')}</td>
                    <td>{row.get('away_team', '')}</td>
                    <td>{row.get('status', '')}</td>
                    <td>{score}</td>
                    <td>{corners}</td>
                    <td>{yellow}</td>
                    <td>{row.get('source', '')}</td>
                </tr>
        """)
    
    # Use simple replace instead of .format() to avoid issues with CSS/JS curly braces
    final_html = html_template.replace("{date_options}", date_options)\
                              .replace("{league_options}", league_options)\
                              .replace("{team_options}", team_options)\
                              .replace("{table_rows}", "".join(rows))
    
    try:
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(final_html)
        logger.info(f"Results HTML generated: {output_file}")
    except Exception as e:
        logger.error(f"Failed to write HTML file: {e}")

if __name__ == "__main__":
    import logging
    logging.basicConfig(level=logging.INFO)
    generate_results_html()
