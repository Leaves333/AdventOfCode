import Data.IntMap.Strict (IntMap)
import Data.IntMap.Strict qualified as IntMap

import Data.List (find)
import Data.List.Split
import System.IO

solve :: IntMap Int -> Int -> Int
solve state i =
    let opcode = state IntMap.! i
        a = state IntMap.! (state IntMap.! (i + 1))
        b = state IntMap.! (state IntMap.! (i + 2))
        write_index = state IntMap.! (i + 3)
     in case opcode of
            99 -> state IntMap.! 0
            1 -> solve (IntMap.insert write_index (a + b) state) (i + 4)
            2 -> solve (IntMap.insert write_index (a * b) state) (i + 4)
            _ -> error $ "bad opcode: " ++ (show opcode)

part1 nums =
    let state =
            (IntMap.fromList [(1, 12), (2, 2)])
                `IntMap.union` (IntMap.fromList (zip [0 ..] nums))
     in solve state 0

test nums noun verb =
    let state =
            (IntMap.fromList [(1, noun), (2, verb)])
                `IntMap.union` (IntMap.fromList (zip [0 ..] nums))
     in solve state 0

target = 19690720
part2 nums =
    let states = [(n, v) | n <- [0 .. 100], v <- [0 .. 100]]
        result = Data.List.find (\(n, v) -> test nums n v == target) states
     in case result of
            Just (noun, verb) -> 100 * noun + verb
            Nothing -> error "no solution found!"

main = do
    contents <- readFile "day2.txt"
    let nums = map read $ splitOn "," $ init contents :: [Int]
    putStrLn $
        "part 1: " ++ (show (part1 nums)) ++ "\n" ++ "part 2: " ++ (show (part2 nums))
