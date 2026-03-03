import 'package:flutter/material.dart';

class LoginScreen extends StatelessWidget {
  const LoginScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: Center(
        child: ElevatedButton(
          child: const Text("Login with Google"),
          onPressed: () {
            Navigator.pushNamed(context, "/home");
          },
        ),
      ),
    );
  }
}
