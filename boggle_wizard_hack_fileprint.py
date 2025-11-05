class BoggleSolver:
    def __init__(self, grid, wildcard='_'):
        """
        Initialize the Boggle solver.
        
        Args:
            grid: List of strings representing the grid rows
            wildcard: Character representing wildcard (default '_')
        """
        self.grid = [list(row.upper()) for row in grid]
        self.rows = len(self.grid)
        self.cols = len(self.grid[0]) if self.rows > 0 else 0
        self.wildcard = wildcard
        
        # Load dictionary from dwyl/english-words
        self.dictionary = self._load_dictionary()
        
        # Build a Trie for efficient prefix checking (MAJOR OPTIMIZATION)
        print("Building prefix tree for fast lookup...")
        self.trie = self._build_trie()
        print("✓ Ready to solve!")
    
    def _build_trie(self):
        """Build a trie (prefix tree) from dictionary for fast prefix checking."""
        trie = {}
        for word in self.dictionary:
            node = trie
            for char in word:
                if char not in node:
                    node[char] = {}
                node = node[char]
            node['END'] = True  # Mark end of word
        return trie
    
    def _load_dictionary(self):
        """
        Load dictionary from words_alpha.txt file in the same directory.
        Falls back to built-in dictionary if file not found.
        """
        import os
        
        # Local file in same directory
        dict_file = 'words_alpha.txt'
        
        # Check if file exists locally
        if os.path.exists(dict_file):
            try:
                with open(dict_file, 'r', encoding='utf-8') as f:
                    words = {word.strip().upper() for word in f 
                            if len(word.strip()) >= 4 and word.strip().isalpha()}
                print(f"✓ Loaded {len(words):,} words from {dict_file}")
                return words
            except Exception as e:
                print(f"✗ Error loading {dict_file}: {e}")
                print("Using built-in fallback dictionary...")
                return self._get_fallback_dictionary()
        else:
            print(f"✗ {dict_file} not found in current directory")
            print("Using built-in fallback dictionary...")
            return self._get_fallback_dictionary()
    
    def _get_fallback_dictionary(self):
        """Return built-in fallback dictionary if file not found."""
        words = {
            # 4-letter words
            'ACHE', 'ACID', 'ACRE', 'AGED', 'AIDE', 'AIRS', 'AERO', 'ARCH', 'ARCS', 'ARES', 'ARTS',
            'BEES', 'BEEF', 'BEER', 'BEET', 'BEEN', 'BODE', 'BORE', 'BORN', 'BOSS', 'BOTH',
            'CAFE', 'CANE', 'CANS', 'CANT', 'CAPE', 'CAPS', 'CARE', 'CARS', 'CART', 'CASE',
            'CAST', 'CATS', 'CEDE', 'CHEF', 'CHON', 'COAT', 'COBS', 'CODA', 'CODE', 'CODS',
            'COED', 'COFT', 'CONS', 'CONE', 'COON', 'COOS', 'COOT', 'COPE', 'COPS', 'CORE',
            'CORN', 'COSE', 'COSS', 'COST', 'COZE', 'COZY', 'CREE', 'DECO', 'DEER', 'DEES',
            'DOCK', 'DOCS', 'DODO', 'DOES', 'DOFF', 'DONE', 'DOSE', 'DOSS', 'DOTS', 'ECHO',
            'ECOS', 'ECHE', 'EDOS', 'EELS', 'ERGO', 'EROS', 'ETCH', 'ETHS', 'EWER', 'EWES',
            'FACE', 'FACT', 'FADE', 'FADO', 'FADS', 'FANS', 'FARE', 'FARO', 'FARS', 'FAST',
            'FATE', 'FATS', 'FAZE', 'FEAT', 'FEED', 'FEES', 'FEET', 'FENS', 'FERN', 'FEST',
            'FETE', 'FETS', 'FOES', 'FOHN', 'FOND', 'FONS', 'FONT', 'FOOD', 'FOOL', 'FOOT',
            'FORE', 'FORT', 'FOSS', 'FROE', 'FROS', 'HERO', 'HERN', 'HERO', 'HERS', 'HEST',
            'HETH', 'HETS', 'HOES', 'HONE', 'HONS', 'HOOD', 'HOOF', 'HOOT', 'HOPE', 'HOPS',
            'HORN', 'HOSE', 'HOST', 'HOTS', 'NERD', 'NODS', 'NOES', 'NONE', 'NONS', 'NOON',
            'NOPE', 'NOSH', 'NOSE', 'NOSY', 'NOTE', 'OCHE', 'ODDS', 'ODES', 'ODOR', 'ADOS',
            'OARS', 'OAST', 'OATS', 'ODES', 'ODOR', 'ONES', 'ONTO', 'OOPS', 'OOZE', 'OOZY',
            'OPTS', 'ORCA', 'ORCS', 'ORES', 'ORTS', 'OSAR', 'OSES', 'OAST', 'RECS', 'REDE',
            'REDO', 'REDS', 'REED', 'REEF', 'REES', 'REST', 'RETE', 'RETS', 'RHOS', 'RODE',
            'RODS', 'ROES', 'ROOF', 'ROOM', 'ROOT', 'ROPE', 'ROSE', 'ROSY', 'ROTE', 'ROTS',
            'SEAR', 'SEAS', 'SEAT', 'SECT', 'SEED', 'SEEK', 'SEEM', 'SEEN', 'SEEP', 'SEER',
            'SEES', 'SERF', 'SERE', 'SERS', 'SETS', 'SEWS', 'SHOD', 'SHOE', 'SHOO', 'SHOP',
            'SHOT', 'SOCA', 'SOCS', 'SODA', 'SODS', 'SOFT', 'SOON', 'SOOT', 'SOPH', 'SOPS',
            'SORE', 'SORN', 'SORT', 'SOSS', 'SOTS', 'STAR', 'TACO', 'TADS', 'TANS', 'TARE',
            'TARN', 'TARO', 'TARS', 'TART', 'TATS', 'TEAS', 'TEDS', 'TEES', 'TENS', 'TERN',
            'TEST', 'TETH', 'TETS', 'THEE', 'THEN', 'THRO', 'TODS', 'TOED', 'TOES', 'TOFF',
            'TOFT', 'TONE', 'TONS', 'TOON', 'TOOT', 'TOPS', 'TORC', 'TORE', 'TORN', 'TORO',
            'TORS', 'TORT', 'TOSS', 'TOST', 'TOTS', 'TREE', 'TRES', 'TRET', 'TROD', 'TSAR',
            'ZEDS', 'ZERO', 'ZEST', 'ZETA', 'ZONE', 'ZONK', 'ZOOM', 'ZOON', 'ZOOS',
            
            # 5-letter words
            'ACHES', 'ACRES', 'ARCED', 'ARCHS', 'ARSED', 'ARTSY', 'BEEFS', 'BEEFY', 'BEERS',
            'BEETS', 'BODES', 'BORED', 'BORER', 'BORES', 'BOSSY', 'CAFES', 'CANES', 'CANTS',
            'CAPES', 'CARED', 'CARER', 'CARES', 'CARNS', 'CARPS', 'CARTS', 'CASED', 'CASES',
            'CASTS', 'CEDED', 'CEDER', 'CEDES', 'CHEFS', 'COATS', 'CODAS', 'CODED', 'CODER',
            'CODES', 'COEDS', 'CONES', 'COONS', 'COOPS', 'COOTS', 'COPED', 'COPES', 'CORED',
            'CORER', 'CORES', 'CORNS', 'CORNY', 'CORPS', 'CORSE', 'COSES', 'COSTS', 'COTES',
            'COZEN', 'COZES', 'CREED', 'CREES', 'DECOS', 'DECOR', 'DEERS', 'DOCKS', 'DODGE',
            'DODOS', 'DOERS', 'DOFFS', 'DOSED', 'DOSER', 'DOSES', 'DOTED', 'DOTER', 'DOTES',
            'ECHOS', 'ERODE', 'ESTER', 'ETHOS', 'EWERS', 'FACED', 'FACER', 'FACES', 'FACTS',
            'FADED', 'FADER', 'FADES', 'FADOS', 'FARED', 'FARER', 'FARES', 'FAROS', 'FARTS',
            'FASTS', 'FATED', 'FATES', 'FAZED', 'FAZES', 'FEAST', 'FEATS', 'FEEDS', 'FEELS',
            'FEENS', 'FERNS', 'FERNY', 'FESTS', 'FETED', 'FETES', 'FETOR', 'FONDS', 'FONTS',
            'FOODS', 'FOOLS', 'FOOTS', 'FOOTY', 'FORCE', 'FORES', 'FORGE', 'FORGO', 'FORKS',
            'FORMS', 'FORTS', 'FREER', 'FREES', 'FREON', 'FRESH', 'FRETS', 'FROCK', 'FROES',
            'FROND', 'FRONS', 'FRONT', 'FROST', 'FROZE', 'HERON', 'HERNS', 'HEROS', 'HESTS',
            'HOERS', 'HONED', 'HONER', 'HONES', 'HOODS', 'HOOFS', 'HOOPS', 'HOOTS', 'HOPED',
            'HOPER', 'HOPES', 'HORNS', 'HORNY', 'HORSE', 'HOSED', 'HOSER', 'HOSES', 'HOSTS',
            'NERDS', 'NERDY', 'NESTS', 'NODES', 'NONES', 'NOONS', 'NOPED', 'NOPES', 'NOSED',
            'NOSES', 'NOSEY', 'NOTED', 'NOTER', 'NOTES', 'OARED', 'OASES', 'OASTS', 'OCHER',
            'OCHES', 'ODORS', 'OFFED', 'OFFER', 'OFTEN', 'OOZED', 'OOZES', 'ORCAS', 'ORDER',
            'OTTER', 'RECTA', 'RECTO', 'REDAN', 'REDOS', 'REEDS', 'REEDY', 'REEFS', 'REEFY',
            'RESET', 'RESTS', 'RETCH', 'RETES', 'RETRO', 'RODES', 'ROODS', 'ROOFS', 'ROOMS',
            'ROOMY', 'ROOSE', 'ROOST', 'ROOTS', 'ROOTY', 'ROPED', 'ROPER', 'ROPES', 'ROSED',
            'ROSES', 'ROSET', 'ROTAS', 'ROTED', 'ROTES', 'ROTOR', 'ROTOS', 'SCARE', 'SCARF',
            'SCARP', 'SCARS', 'SCART', 'SCARY', 'SCORE', 'SCORN', 'SCOTS', 'SEALS', 'SEAMS',
            'SEARS', 'SEATS', 'SECTS', 'SEEDS', 'SEEDY', 'SEEKS', 'SEEMS', 'SEEPS', 'SEEPY',
            'SEERS', 'SERFS', 'SERER', 'SERES', 'SERVO', 'SHOED', 'SHOER', 'SHOES', 'SHONE',
            'SHOOF', 'SHOON', 'SHOOS', 'SHOOT', 'SHOPS', 'SHORE', 'SHORN', 'SHORT', 'SHOTS',
            'SODAS', 'SOFTS', 'SOFTY', 'SONAR', 'SONDE', 'SONES', 'SONSO', 'SOONER', 'SOPHY',
            'SORED', 'SORER', 'SORES', 'SORNS', 'SORRY', 'SORTA', 'SORTS', 'SOTHS', 'STARS',
            'START', 'STEED', 'STEEP', 'STEER', 'STERN', 'STEWS', 'TACOS', 'TARNS', 'TAROS',
            'TARPS', 'TARRY', 'TARTS', 'TEASE', 'TEATS', 'TEENS', 'TEENY', 'TERNS', 'TERSE',
            'TERTS', 'TESTS', 'TESTY', 'THEES', 'THENS', 'THERE', 'THERM', 'THESE', 'THORN',
            'THORO', 'THORP', 'THOSE', 'THREE', 'THREW', 'THROB', 'THROE', 'THROW', 'TOADS',
            'TOAST', 'TOFFS', 'TOFTS', 'TOGAS', 'TONED', 'TONER', 'TONES', 'TONGS', 'TOONS',
            'TOOTH', 'TOOTS', 'TOPED', 'TOPER', 'TOPES', 'TOPHS', 'TORCS', 'TORES', 'TOROS',
            'TOROT', 'TORSO', 'TORTE', 'TORTS', 'TORUS', 'TOTED', 'TOTER', 'TOTES', 'TREES',
            'TREND', 'TRESS', 'TRETS', 'TRODE', 'TRODS', 'TRONE', 'TROOP', 'TROPE', 'TROTS',
            'TSARS', 'ZEROS', 'ZESTS', 'ZESTY', 'ZETAS', 'ZONED', 'ZONER', 'ZONES', 'ZONKS',
            'ZOOMS', 'ZOONS',
            
            # 6-letter words
            'ARCHED', 'ARCHER', 'ARCHES', 'BEEFER', 'BEEFED', 'BEEPER', 'BOOTED', 'BOOTER',
            'BORERS', 'CAFTAN', 'CARERS', 'CARPED', 'CARPER', 'CARPED', 'CASTED', 'CASTER',
            'CASTES', 'CEDERS', 'CODERS', 'CODONS', 'CONFER', 'COOPED', 'COOPER', 'COOLED',
            'COOLER', 'COPERS', 'CORERS', 'CORNED', 'CORNER', 'CORPSE', 'CORSET', 'COSHED',
            'COSHER', 'COSHES', 'COSTED', 'COSTER', 'CRESTS', 'DECORS', 'DECREE', 'DODGER',
            'DODGES', 'DOSERS', 'DOTERS', 'DOTTED', 'DOTTER', 'ERODED', 'ERODES', 'ESCORT',
            'ESTERS', 'ETHERS', 'FACERS', 'FADERS', 'FARERS', 'FASTED', 'FASTER', 'FEASTS',
            'FEEDER', 'FEELER', 'FENDED', 'FENDER', 'FERNER', 'FETORS', 'FORCED', 'FORCER',
            'FORCES', 'FORDED', 'FORGER', 'FORGES', 'FORGOT', 'FORKED', 'FORMED', 'FORMER',
            'FOYERS', 'FREEST', 'FREEZE', 'FRESCO', 'FROZEN', 'HERDER', 'HERONS', 'HERPES',
            'HORNED', 'HORNET', 'HORSES', 'HORSEY', 'HORSED', 'HOSERS', 'HOSTED', 'NOODLE',
            'NOSHED', 'NOSHER', 'NOSHES', 'NOTERS', 'ODORED', 'OFFERS', 'OOZERS', 'ORDERS',
            'ORCANE', 'RECOIL', 'RECORD', 'RECTOS', 'REEDED', 'REEFER', 'REEKER', 'REESTS',
            'ROOMED', 'ROOMER', 'ROOSED', 'ROOSER', 'ROOSTS', 'ROOTED', 'ROOTER', 'ROPERS',
            'ROSIER', 'ROSTER', 'ROTORS', 'SCORES', 'SCORER', 'SCORNS', 'SCOTER', 'SEARED',
            'SEARER', 'SECTOR', 'SEEDER', 'SEEKER', 'SEEMED', 'SEEMER', 'SEEPED', 'SEEPER',
            'SEREST', 'SERVER', 'SERVED', 'SERVES', 'SHOERS', 'SHOOTS', 'SHORED', 'SHORER',
            'SHORES', 'SHORTS', 'SOFTEN', 'SOFTER', 'SOONER', 'SOOTED', 'SOPHER', 'SORBED',
            'SORDOR', 'SOREST', 'SORTED', 'SORTER', 'STEEDS', 'STEEPS', 'STEERS', 'STERNS',
            'STERNO', 'TEASED', 'TEASEL', 'TEASER', 'TEASES', 'TERSER', 'TESTED', 'TESTER',
            'THESES', 'THESIS', 'THORNS', 'THORNY', 'THORON', 'THREES', 'THROES', 'THRONE',
            'THROWS', 'TOASTS', 'TONERS', 'TOOTED', 'TOOTER', 'TOPERS', 'TORERO', 'TORQUE',
            'TORSOS', 'TORTES', 'TOTERS', 'TREBLE', 'TRENDS', 'TRENDY', 'TROOPS', 'TROPES',
            'ZONERS',
            
            # 7+ letter words
            'ARCHERS', 'ARCHEST', 'BEEPERS', 'BOOTERS', 'CARPERS', 'CASTERS', 'COASTED',
            'COASTER', 'COOLERS', 'COOPERS', 'CORNERS', 'CORPSES', 'CORSETS', 'COSTERS',
            'CREASES', 'DECREES', 'DODGERS', 'DOTTERS', 'ERODING', 'ESCORTS', 'FEEDERS',
            'FENDERS', 'FORCERS', 'FORGERS', 'FORMERS', 'FREEZES', 'FREEZER', 'FRESCOS',
            'HERDERS', 'HORNETS', 'NOODLES', 'NOSHERS', 'REEFERS', 'ROOTERS', 'ROOSTED',
            'ROOSTER', 'SCORERS', 'SCORNED', 'SCORNER', 'SECTORS', 'SEEDERS', 'SEEMERS',
            'SEEPERS', 'SERVERS', 'SHORTED', 'SHORTER', 'SOFTENS', 'SOONEST', 'SOPHERS',
            'SORTERS', 'STEERED', 'STEERER', 'TEASERS', 'TESTERS', 'THRONES', 'TOOTERS',
            'TOREROS', 'TORQUES', 'TREBLES', 'HEROINE', 'HEROINS', 'HEROISM', 'THEREON',
            'THEREOF', 'THERETO',
        }
        return words
    
    def get_neighbors(self, row, col):
        """Get all valid neighboring positions (8 directions)."""
        neighbors = []
        for dr in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                if dr == 0 and dc == 0:
                    continue
                nr, nc = row + dr, col + dc
                if 0 <= nr < self.rows and 0 <= nc < self.cols:
                    neighbors.append((nr, nc))
        return neighbors
    
    def dfs(self, row, col, visited, current_word, current_path, results, trie_node=None):
        """
        Depth-first search to find all words starting from (row, col).
        OPTIMIZED with Trie pruning.
        
        Args:
            row, col: Current position
            visited: Set of visited positions in current path
            current_word: Word built so far
            current_path: List of positions in current path
            results: Dictionary to store found words and their paths
            trie_node: Current node in the trie (for prefix checking)
        """
        # Mark current position as visited
        visited.add((row, col))
        current_path.append((row, col))
        
        # Get current letter (handle wildcard)
        letter = self.grid[row][col]
        
        if letter == self.wildcard:
            # For wildcard, only try letters that could form valid prefixes
            letters_to_try = []
            if trie_node is None:
                trie_node = self.trie
            for char in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ':
                if char in trie_node:
                    letters_to_try.append(char)
        else:
            letters_to_try = [letter]
        
        for try_letter in letters_to_try:
            word = current_word + try_letter
            
            # Get next trie node
            if trie_node is None:
                next_trie_node = self.trie.get(try_letter)
            else:
                next_trie_node = trie_node.get(try_letter)
            
            # OPTIMIZATION: Stop if this prefix can't lead to any word
            if next_trie_node is None:
                continue
            
            # Check if word is valid and at least 4 letters
            if len(word) >= 4 and 'END' in next_trie_node:
                if word not in results:
                    results[word] = current_path.copy()
            
            # Continue searching (with reasonable depth limit)
            if len(word) < 15:
                # Explore neighbors
                for nr, nc in self.get_neighbors(row, col):
                    if (nr, nc) not in visited:
                        self.dfs(nr, nc, visited, word, current_path, results, next_trie_node)
        
        # Backtrack
        visited.remove((row, col))
        current_path.pop()
    
    def find_all_words(self):
        """Find all valid words in the grid."""
        results = {}
        
        # Try starting from each position in the grid
        for row in range(self.rows):
            for col in range(self.cols):
                self.dfs(row, col, set(), '', [], results)
        
        return results
    
    def format_path(self, path):
        """Format a path as a readable string."""
        return ' → '.join([f'{self.grid[r][c]}({r},{c})' for r, c in path])
    
    def print_results(self, results):
        """Print all found words with their paths."""
        if not results:
            print("No words found!")
            return
        
        # Sort by length (descending) then alphabetically
        sorted_words = sorted(results.keys(), key=lambda w: (-len(w), w))
        
        print(f"\nFound {len(results)} words:\n")
        
        current_length = None
        for word in sorted_words:
            if len(word) != current_length:
                current_length = len(word)
                print(f"\n{current_length}-letter words:")
                print("-" * 40)
            
            path = results[word]
            print(f"{word:15} {self.format_path(path)}")
    
    def save_results_txt(self, results, filename='boggle_results.txt'):
        """Save results to a text file."""
        with open(filename, 'w', encoding='utf-8') as f:
            f.write("=" * 60 + "\n")
            f.write("BOGGLE SOLVER RESULTS\n")
            f.write("=" * 60 + "\n\n")
            
            f.write("Grid:\n")
            for row in self.grid:
                f.write(' '.join(row) + '\n')
            f.write("\n")
            
            if not results:
                f.write("No words found!\n")
                return
            
            # Sort by length (descending) then alphabetically
            sorted_words = sorted(results.keys(), key=lambda w: (-len(w), w))
            
            f.write(f"Total words found: {len(results)}\n")
            f.write("=" * 60 + "\n\n")
            
            current_length = None
            for word in sorted_words:
                if len(word) != current_length:
                    current_length = len(word)
                    f.write(f"\n{current_length}-LETTER WORDS:\n")
                    f.write("-" * 60 + "\n")
                
                path = results[word]
                f.write(f"{word:15} {self.format_path(path)}\n")
        
        print(f"\n✓ Results saved to {filename}")
    
    def save_results_json(self, results, filename='boggle_results.json'):
        """Save results to a JSON file."""
        import json
        
        # Convert results to JSON-friendly format
        json_data = {
            'grid': [''.join(row) for row in self.grid],
            'total_words': len(results),
            'words': []
        }
        
        # Sort by length (descending) then alphabetically
        sorted_words = sorted(results.keys(), key=lambda w: (-len(w), w))
        
        for word in sorted_words:
            path = results[word]
            json_data['words'].append({
                'word': word,
                'length': len(word),
                'path': [{'row': r, 'col': c, 'letter': self.grid[r][c]} for r, c in path]
            })
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(json_data, f, indent=2, ensure_ascii=False)
        
        print(f"✓ Results saved to {filename}")


# Example usage
if __name__ == "__main__":
    # Your grid
    grid = [
        "SEMOS",
        "AAHIO",
        "TFAPT",
        "XPEON",
        "ESOLE"
    ]
    
    print("Boggle Grid:")
    for row in grid:
        print(' '.join(row))
    print()
    
    # Create solver (will auto-load word list if available)
    solver = BoggleSolver(grid, wildcard='_')
    
    results = solver.find_all_words()
    solver.print_results(results)
    
    # Save to files
    solver.save_results_txt(results, 'boggle_results.txt')
    solver.save_results_json(results, 'boggle_results.json')
    
    print(f"\n\nTotal words found: {len(results)}")