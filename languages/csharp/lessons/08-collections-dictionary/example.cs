namespace _08_collections_dictionary;

public static class Exercise
{
    public static int GetOrZero(Dictionary<string,int> d, string key) => d.TryGetValue(key, out var v) ? v : 0;
}
