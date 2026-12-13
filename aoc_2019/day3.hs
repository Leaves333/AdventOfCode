import Data.List.Split (splitOn)
import Data.Map (Map)
import Data.Map qualified as Map

data PathSegment = PathSegment {ps_dir :: Char, ps_dist :: Int}
    deriving (Show)

path_segment_from :: String -> PathSegment
path_segment_from str =
    PathSegment (str !! 0) (read (drop 1 str))

parse_wires input =
    let wires = words input
        first_wire = map path_segment_from $ splitOn "," (wires !! 0)
        second_wire = map path_segment_from $ splitOn "," (wires !! 1)
     in (first_wire, second_wire)

coords_for_wire :: [PathSegment] -> Map (Int, Int) Int
coords_for_wire path =
    let helper acc (x, y) depth path =
            case path of
                [] -> acc
                (cur : remaining) ->
                    let new_depth = depth + 1
                        new_pos = case ps_dir cur of
                            'U' -> (x, y + 1)
                            'D' -> (x, y - 1)
                            'L' -> (x - 1, y)
                            'R' -> (x + 1, y)
                        new_acc = case Map.lookup new_pos acc of
                            Nothing -> Map.insert new_pos new_depth acc
                            Just _ -> acc
                        remaining_path = case ps_dist cur of
                            1 -> remaining
                            x -> PathSegment (ps_dir cur) (ps_dist cur - 1) : remaining
                     in helper new_acc new_pos new_depth remaining_path
     in helper Map.empty (0, 0) 0 path

combine_coords first second =
    Map.intersectionWith (\x y -> x + y) first second

manhattan_dist (x, y) = abs x + abs y

part1 (first_wire, second_wire) =
    let first_coords = coords_for_wire first_wire
        second_coords = coords_for_wire second_wire
        intersection = combine_coords first_coords second_coords
     in minimum $ map manhattan_dist $ Map.keys intersection

part2 (first_wire, second_wire) =
    let first_coords = coords_for_wire first_wire
        second_coords = coords_for_wire second_wire
        intersection = combine_coords first_coords second_coords
     in minimum $ Map.elems intersection

main = do
    contents <- readFile "day3.txt"
    let wires = parse_wires contents
    putStrLn $
        "part 1: " ++ show (part1 wires) ++ "\n" ++ "part 2: " ++ show (part2 wires)
